from PIL import Image
import numpy as np
import random
from tabulate import tabulate
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_OUTPUTS_DIR = PROJECT_ROOT / "outputs" / "examples"
INPUT_2000_PATH = EXAMPLE_OUTPUTS_DIR / "LULC_NK_2000.png"
INPUT_2010_PATH = EXAMPLE_OUTPUTS_DIR / "LULC_NK_2010.png"
INPUT_2024_PATH = EXAMPLE_OUTPUTS_DIR / "LULC_NK_2024.png"
PREDICTED_2024_PATH = EXAMPLE_OUTPUTS_DIR / "LULC_Predicted_2024.png"

# --- LULC Class Definitions and Color Mappings ---
# Define class names and their corresponding RGB color values
CLASS_CONFIG = {
    "tree_cover":           {"id": 0, "color": np.array([0, 100, 0])},
    "shrubland":            {"id": 1, "color": np.array([106, 13, 173])},
    "grassland":            {"id": 2, "color": np.array([255, 255, 76])},
    "cropland":             {"id": 3, "color": np.array([240, 150, 255])},
    "builtup":              {"id": 4, "color": np.array([250, 0, 0])},
    "bare_sparse_veg":      {"id": 5, "color": np.array([88, 45, 13])},
    "snow_ice":             {"id": 6, "color": np.array([240, 240, 240])},
    "permanent_water":      {"id": 7, "color": np.array([0, 100, 200])},
    "herbaceous_wetland":   {"id": 8, "color": np.array([0, 150, 160])},
    "sparse_tree_cover":    {"id": 9, "color": np.array([0, 207, 117])},
    "moss_lichen":          {"id": 10, "color": np.array([250, 230, 160])},
    "aquatic_veg":          {"id": 11, "color": np.array([135, 206, 235])},
}
N_CLASSES = len(CLASS_CONFIG)
BUILTUP_CLASS_INDEX = CLASS_CONFIG["builtup"]["id"]
CLASS_NAMES = list(CLASS_CONFIG.keys())

# --- IMPROVEMENT: Efficient Color Mapping ---
# Create efficient lookup structures to replace the slow if/elif chains
COLOR_TO_ID_MAP = {tuple(v["color"]): v["id"] for k, v in CLASS_CONFIG.items()}
ID_TO_COLOR_MAP = [v["color"] for k, v in sorted(CLASS_CONFIG.items(), key=lambda item: item[1]['id'])]
UNKNOWN_COLOR = np.array([255, 255, 255]) # White for unknown pixels

def get_class_id(rgb_pixel: np.ndarray) -> int:
    """Efficiently map an RGB pixel to a class ID using a dictionary lookup."""
    return COLOR_TO_ID_MAP.get(tuple(rgb_pixel), N_CLASSES) # Return N_CLASSES if color not found

def get_rgb_color(class_id: int) -> np.ndarray:
    """Efficiently map a class ID to an RGB color using a list lookup."""
    if 0 <= class_id < N_CLASSES:
        return ID_TO_COLOR_MAP[class_id]
    return UNKNOWN_COLOR

class MarkovImage:
    # --- BUG FIX: Corrected constructor name from _init_ to __init__ ---
    def __init__(self, data: np.ndarray):
        """Initializes the MarkovImage object."""
        self.npimg = data
        self.imgH, self.imgL, _ = self.npimg.shape

        # Pre-compute class IDs and neighborhood keys for the entire image
        print("Processing image: Caching pixel classes and neighborhoods...")
        self.class_ids = np.apply_along_axis(get_class_id, axis=2, arr=self.npimg)
        self.neighborhood_keys = self._compute_all_neighborhoods()
        print("Processing complete.")

    @classmethod
    def from_file(cls, filepath: str):
        """Load a PNG image and create a MarkovImage instance."""
        img = Image.open(filepath).convert('RGB')
        return cls(np.array(img))

    def _compute_all_neighborhoods(self) -> np.ndarray:
        """Computes neighborhood keys for all pixels in a vectorized manner (more efficient)."""
        keys = np.full((self.imgH, self.imgL), -1, dtype=np.int64)
        for i in range(1, self.imgH - 1):
            for j in range(1, self.imgL - 1):
                # Only process pixels with valid class IDs
                if self.class_ids[i, j] < N_CLASSES:
                    neighbors = [
                        self.class_ids[i-1, j-1], self.class_ids[i-1, j], self.class_ids[i-1, j+1],
                        self.class_ids[i,   j-1],                           self.class_ids[i,   j+1],
                        self.class_ids[i+1, j-1], self.class_ids[i+1, j], self.class_ids[i+1, j+1]
                    ]
                    # Ensure all neighbors are valid before creating a key
                    if all(n < N_CLASSES for n in neighbors):
                        key = self.class_ids[i, j] * (N_CLASSES**8) # Give current pixel highest weight
                        for idx, neighbor_id in enumerate(neighbors):
                            key += neighbor_id * (N_CLASSES**idx)
                        keys[i, j] = key
        return keys

# --- LOGIC IMPROVEMENT: Simplified CAgen to use one time interval for clarity ---
def generate_ca_rules(img1: MarkovImage, img2: MarkovImage) -> Dict[np.int64, List[float]]:
    """Generate CA transition probabilities based on changes from img1 to img2."""
    if img1.imgH != img2.imgH or img1.imgL != img2.imgL:
        raise ValueError("Image dimensions must match")

    occurrences = {}
    for i in range(img1.imgH):
        for j in range(img1.imgL):
            key = img1.neighborhood_keys[i, j]
            if key != -1:
                if key not in occurrences:
                    occurrences[key] = [0] * N_CLASSES

                next_class = img2.class_ids[i, j]
                if next_class < N_CLASSES:
                    occurrences[key][next_class] += 1

    # Convert counts to cumulative probabilities
    for key, counts in occurrences.items():
        total = sum(counts)
        if total > 0:
            probs = [count / total for count in counts]
            # Create cumulative distribution
            for k in range(1, N_CLASSES):
                probs[k] += probs[k-1]
            occurrences[key] = probs

    return occurrences

def predict_ca_markov(
    ca_rules: Dict[np.int64, List[float]],
    initial_img: MarkovImage,
    suitability_map: np.ndarray,
    filename: str = "predicted_lulc.png",
    oldname: str = "Initial",
    newname: str = "Predicted"
) -> np.ndarray:
    """Predict future LULC using the CA-Markov model with a suitability map."""
    predicted_img_array = np.full_like(initial_img.npimg, fill_value=255)

    for i in range(initial_img.imgH):
        for j in range(initial_img.imgL):
            current_class = initial_img.class_ids[i, j]

            # Stability rule: built-up areas do not change
            if current_class == BUILTUP_CLASS_INDEX:
                predicted_img_array[i, j] = get_rgb_color(BUILTUP_CLASS_INDEX)
                continue

            neighborhood_key = initial_img.neighborhood_keys[i, j]

            if neighborhood_key in ca_rules:
                # --- BUG FIX: Correct probability modification logic ---
                # 1. Get the cumulative probabilities from the learned rules
                cumulative_probs = ca_rules[neighborhood_key]

                # 2. Convert cumulative probabilities back to individual probabilities
                indiv_probs = [0.0] * N_CLASSES
                indiv_probs[0] = cumulative_probs[0]
                for k in range(1, N_CLASSES):
                    indiv_probs[k] = cumulative_probs[k] - cumulative_probs[k-1]

                # 3. Modify the probability for the 'built-up' class based on suitability
                # We use a weighted average to ensure the result is still a probability
                suitability_score = suitability_map[i, j]
                original_prob = indiv_probs[BUILTUP_CLASS_INDEX]
                indiv_probs[BUILTUP_CLASS_INDEX] = (original_prob + suitability_score) / 2.0

                # 4. Re-normalize all probabilities so they sum to 1
                total_prob = sum(indiv_probs)
                if total_prob > 0:
                    final_probs = [p / total_prob for p in indiv_probs]
                else:
                    final_probs = indiv_probs

                # 5. Create a new cumulative distribution for prediction
                final_cumulative_probs = [0.0] * N_CLASSES
                final_cumulative_probs[0] = final_probs[0]
                for k in range(1, N_CLASSES):
                    final_cumulative_probs[k] = final_cumulative_probs[k-1] + final_probs[k]
                final_cumulative_probs[-1] = 1.0 # Ensure it ends at 1.0

                # 6. Perform stochastic prediction
                rand_val = random.random()
                for k in range(N_CLASSES):
                    if rand_val <= final_cumulative_probs[k]:
                        predicted_img_array[i, j] = get_rgb_color(k)
                        break
            else:
                # If neighborhood is unknown, the pixel remains unchanged
                predicted_img_array[i, j] = get_rgb_color(current_class)

    # Save and display the result
    img = Image.fromarray(predicted_img_array, 'RGB')
    img.save(filename)
    img.show()

    # Print comparison table
    predicted_markov_img = MarkovImage(predicted_img_array)
    c = compare(initial_img, predicted_markov_img)
    headers = ["Class"] + CLASS_NAMES
    row1 = [oldname] + c[0]
    row2 = [newname] + c[1]

    # Calculate percentage change
    change_row = ["Change %"]
    for old, new in zip(c[0], c[1]):
        if old > 0:
            change = ((new - old) / old) * 100
            change_row.append(f"{change:.2f}%")
        else:
            change_row.append("N/A")

    table = [row1, row2, change_row]
    print(tabulate(table, headers=headers, tablefmt='fancy_grid'))

    return predicted_img_array

def compare(img1: MarkovImage, img2: MarkovImage) -> List[List[int]]:
    """Compare class areas between two images by counting pixels."""
    if img1.imgH != img2.imgH or img1.imgL != img2.imgL:
        raise ValueError("Image dimensions must match")

    counts1 = [np.count_nonzero(img1.class_ids == i) for i in range(N_CLASSES)]
    counts2 = [np.count_nonzero(img2.class_ids == i) for i in range(N_CLASSES)]

    return [counts1, counts2]

def load_spatial_factors(image_height: int, image_width: int) -> Dict[str, np.ndarray]:
    """Placeholder function to load or generate spatial factor data."""
    print("Generating dummy spatial factors (slope, proximity to roads)...")
    slope = np.random.rand(image_height, image_width) * 20  # 0-20 degrees
    proximity_to_roads = np.random.rand(image_height, image_width) # 0-1 (1 is closer)
    return {"slope": slope, "proximity_to_roads": proximity_to_roads}

def create_suitability_map(spatial_factors: Dict[str, np.ndarray]) -> np.ndarray:
    """Creates a suitability map for 'built-up' class using Multi-Criteria Evaluation."""
    print("Performing MCE to create suitability map for built-up areas...")
    # Lower slope is better (normalize so 1 is best)
    normalized_slope = 1 - (spatial_factors["slope"] / 20)
    # Higher proximity is better
    normalized_proximity = spatial_factors["proximity_to_roads"]

    # Combine factors with equal weights (simple weighted overlay)
    suitability_map = (normalized_slope * 0.5) + (normalized_proximity * 0.5)
    return suitability_map

# --- Main Execution Block ---
if __name__ == "__main__":
    try:
        print("Loading historical LULC images...")
        # Load all three images: 2000 and 2010 for training, 2024 for validation.
        img2000 = MarkovImage.from_file(INPUT_2000_PATH)
        img2010 = MarkovImage.from_file(INPUT_2010_PATH)
        img2024_actual = MarkovImage.from_file(INPUT_2024_PATH)

        # Get image dimensions from a loaded image
        height, width = img2010.imgH, img2010.imgL

        print("\n--- CA-Markov Model: Forecasting 2024 & Validating ---")

        # 1. Generate transition rules from the 2000 -> 2010 change
        print("\n1. Generating CA transition rules from 2000-2010 data...")
        ca_rules = generate_ca_rules(img2000, img2010)

        # 2. Load external spatial data (using dummy data here)
        print("\n2. Loading and preparing spatial factors...")
        spatial_factors = load_spatial_factors(height, width)

        # 3. Create a suitability map for the 'built-up' class
        print("\n3. Creating suitability map...")
        builtup_suitability_map = create_suitability_map(spatial_factors)

        # 4. Predict the 2024 LULC map based on the 2010 map and the learned rules
        print("\n4. Predicting 2024 LULC from 2010 base image...")
        predicted_2024_array = predict_ca_markov(
            ca_rules,
            img2010, # Use 2010 as the base for prediction
            builtup_suitability_map,
            filename=PREDICTED_2024_PATH,
            oldname="2010 (Initial)",
            newname="2024 (Predicted)"
        )

        # --- NEW: Model Validation Step ---
        print("\n\n--- 5. Model Validation: Comparing Predicted 2024 vs. Actual 2024 ---")
        # Create a MarkovImage object from the predicted numpy array for easy comparison
        predicted_2024_img = MarkovImage(predicted_2024_array)

        # Compare pixel counts between the predicted and actual 2024 images
        c_pred, c_actual = compare(predicted_2024_img, img2024_actual)

        headers = ["Image Source"] + CLASS_NAMES
        row1 = ["2024 (Predicted)"] + c_pred
        row2 = ["2024 (Actual)"] + c_actual

        table = [row1, row2]
        print("\n✅ Comparison of Land Cover Area (in pixels):")
        print(tabulate(table, headers=headers, tablefmt='fancy_grid'))

        # Calculate and print the overall pixel-wise accuracy
        correct_pixels = np.sum(predicted_2024_img.class_ids == img2024_actual.class_ids)
        # We exclude the border pixels that are not processed
        total_pixels = (height - 2) * (width - 2)
        accuracy = (correct_pixels / total_pixels) * 100
        print(f"\n🎯 Overall Pixel-wise Accuracy: {accuracy:.2f}%")
        print("This metric shows the percentage of pixels that were correctly predicted for the year 2024.")

    except FileNotFoundError as e:
        print(f"\n❌ ERROR: {e}. Please ensure all image files (2000, 2010, 2024) are in the correct directory.")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
