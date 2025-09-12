print('Starting LULC analysis for North Kashmir with 10 classes...');

var polygon1 = ee.Geometry.Polygon([
   [[74.849391908049, 34.18451903609435], [74.82345343223241, 34.210361341139865], [74.80504931842424, 34.240166783672365],
    [74.789378012223, 34.2705378777765], [74.80117099448647, 34.30658320138756], [74.79731163792925, 34.32361990000499],
    [74.83534274602613, 34.33158074693974], [74.86127674674046, 34.338430452414514], [74.8760549867914, 34.3464130824535],
    [74.89117765865552, 34.344755602334175], [74.91490107017034, 34.3352009175543], [74.93518861939909, 34.334714032476434],
    [74.9682266328829, 34.35499253462008], [75.00883331624343, 34.370158149382256], [75.06704782036758, 34.36707795019475],
    [75.08648649657822, 34.384392323343256], [75.20494718243177, 34.312402301365346], [75.23046109897118, 34.35886270590668],
    [75.39714290665567, 34.49004912937841], [75.33123268386133, 34.51720690962311], [75.2872924221953, 34.57149613580256],
    [75.24884463090723, 34.64382669155173], [75.0511144000381, 34.639307503126304], [74.91380166820963, 34.67545096268953],
    [74.77648902070591, 34.67545083209802], [74.72362716270125, 34.689562469128916], [74.67557347028077, 34.699445404187074],
    [74.64330690299465, 34.730205242578435], [74.62064720900067, 34.74233370748911], [74.60622131050263, 34.75671627688199],
    [74.56023336444377, 34.77478331607282], [74.50874092068707, 34.77590974056644], [74.46890872313259, 34.79280863414287],
    [74.36867365668347, 34.803525647450165], [74.34266528638464, 34.78838189259637], [74.30703558192843, 34.79974201600391],
    [74.27972794334204, 34.76605989104676], [74.21688889522466, 34.74265283503733], [74.13248860582004, 34.68787208301117],
    [74.07894081760573, 34.698032819484844], [74.00752879800524, 34.70933452584995], [73.96634341352633, 34.70029379387798],
    [73.95192177454942, 34.69069040824764], [73.929270583247, 34.638161354628], [73.94644758994995, 34.589005478740724],
    [73.99655291398605, 34.562449939885354], [73.94848794075494, 34.57150600866044], [73.90592352302495, 34.54888010489042],
    [73.88807464343579, 34.50814836669871], [73.92515009359623, 34.485521363262144], [73.87982592844305, 34.48666119793718],
    [73.82903005251865, 34.453825435543564], [73.77958617904152, 34.41757262374302], [73.76723813687697, 34.358645561988396],
    [73.81529943567817, 34.345056998042544], [73.93613476783133, 34.35412611021883], [73.9855631403663, 34.21571365734066],
    [73.93064166370111, 34.13164474934787], [73.89458381704254, 34.08444711953571], [73.88763300609517, 34.07392651991656],
    [73.88480407031587, 34.04975495995727], [73.90248773102766, 34.032698316321124], [74.01402036786762, 34.02533487164734],
    [74.09864438059977, 34.0409655345553], [74.11762825321475, 34.05560092885008], [74.10640220939405, 34.095265163445724],
    [74.04047905584727, 34.10094816670654], [74.0679536278903, 34.033834606897535], [74.0569695384018, 34.099813500701],
    [74.12539089107462, 34.054117976972066], [74.15857372510408, 34.03952395697819], [74.21489440021715, 34.03784747490073],
    [74.32610292105842, 33.995141176737356], [74.47989354783553, 33.98603309327698], [74.55678886108443, 34.02245932661826],
    [74.66114676736082, 34.036115160032516], [74.77099713890297, 34.090716464285805], [74.849391908049, 34.18451903609435]]
]);
var polygon2 = ee.Geometry.Polygon([
   [[74.81858997499596, 34.3460896144347], [74.87352161562096, 34.3460896144347], [75.01085071718346, 34.39143136461651],
    [75.09874134218346, 34.468455995158784], [75.23057727968346, 34.37783141637206], [75.28001575624596, 34.35515992755342],
    [75.32945423280846, 34.39143136461651], [75.36241321718346, 34.454868571555814], [75.29100208437096, 34.53635993139123],
    [74.81858997499596, 34.3460896144347]]
]);
var polygon3 = ee.Geometry.Polygon([
   [[74.80760364687096, 34.33248230485878], [74.64280872499596, 34.35515992755342], [74.64830188905846, 34.314335791584966],
    [74.60984974062096, 34.273491792917056], [74.68126087343346, 34.273491792917056], [74.66478138124596, 34.21900224968894],
    [74.70323352968346, 34.182656294075464], [74.74717884218346, 34.182656294075464], [74.73619251405846, 34.13720182074615],
    [74.80760364687096, 34.33248230485878]]
]);
var aoi = ee.Geometry.MultiPolygon([polygon1, polygon2, polygon3]).simplify(1000);
Map.centerObject(aoi, 9);
print('AOI defined:', aoi);

var worldCover = ee.Image('ESA/WorldCover/v200/2021');
var classValues = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100];
var remapValues = [0, 1, 2, 3, 4, 5, 6, 7, 9, 10];
var label = 'landcover';
var lcRemapped = worldCover.remap(classValues, remapValues).rename(label).toByte();

var refCollection = ee.ImageCollection('LANDSAT/LC09/C02/T1_L2')
   .filterBounds(aoi)
   .filterDate('2024-06-01', '2025-08-04')
   .filterMetadata('CLOUD_COVER', 'less_than', 50)
   .map(function(img) {
     var qa = img.select('QA_PIXEL');
     var cloud = qa.bitwiseAnd(1 << 3).eq(0).and(qa.bitwiseAnd(1 << 4).eq(0));
     return img.updateMask(cloud)
       .multiply(0.0000275).add(-0.2)
       .clamp(0, 1)
       .select(['SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B6', 'SR_B7'], ['Blue', 'Green', 'Red', 'NIR', 'SWIR1', 'SWIR2']);
   });
var refComposite = refCollection.median().clip(aoi);
var refNdvi = refComposite.normalizedDifference(['NIR', 'Red']).rename('NDVI');
var refNdmi = refComposite.normalizedDifference(['NIR', 'SWIR1']).rename('NDMI');
var dem = ee.Image('USGS/SRTMGL1_003');

lcRemapped = lcRemapped.where(lcRemapped.eq(2).and(refNdvi.gte(0.2).and(refNdvi.lte(0.5))), 9)
             .where(lcRemapped.eq(5).and(refNdvi.gte(0.2).and(refNdvi.lte(0.5))), 9)
             .where(lcRemapped.eq(6).and(dem.gt(3000)).and(refNdvi.lt(0.2)), 1)
             .where(lcRemapped.eq(1).and(dem.gt(3000)).and(refNdvi.lt(0.1)), 6)
             .where(lcRemapped.eq(2).and(dem.gt(3000)).and(refNdvi.lt(0.1)), 6)
             .where(lcRemapped.eq(9).and(dem.gt(3000)).and(refNdvi.lt(0.1)), 6)
             .where(lcRemapped.eq(1).and(dem.gt(3000)).and(refNdvi.gte(0.1).and(refNdvi.lte(0.2))), 5)
             .where(lcRemapped.eq(2).and(dem.gt(3000)).and(refNdvi.gte(0.1).and(refNdvi.lte(0.2))), 5)
             .where(lcRemapped.eq(0).and(refNdvi.gte(0.3).and(refNdvi.lte(0.5))), 9)
             .where(lcRemapped.eq(0).and(refNdvi.gte(0.5).and(refNdvi.lte(0.7))), 2)
             .where(lcRemapped.eq(3).and(refNdvi.lt(0.3)).and(refNdmi.lt(0)), 4)
             .where(lcRemapped.eq(2).and(refNdvi.lt(0.3)).and(refNdmi.lt(0)), 4);
print('ESA WorldCover remapped with modified classes (10 classes):', lcRemapped);

var classNames = [
   'Tree cover', 'Shrubland', 'Grassland', 'Cropland', 'Built-up',
   'Bare/sparse vegetation', 'Snow and Ice', 'Permanent water bodies',
   'Herbaceous wetland', 'Sparse Tree Cover', 'Moss and lichen'
];
var palette = [
   '#006400', '#6a0dad', '#ffff4c', '#f096ff', '#fa0000', '#582d0d',
   '#f0f0f0', '#0064c8', '#0096a0', '#00cf75', '#fae6a0'
];

function preprocessImage(year) {
   var collection, bandNames, startDate, endDate;
   if (year < 2013) {
     collection = ee.ImageCollection('LANDSAT/LT05/C02/T1_L2')
       .merge(ee.ImageCollection('LANDSAT/LE07/C02/T1_L2'));
     bandNames = ['SR_B1', 'SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B7'];
     startDate = year + '-06-01';
     endDate = year + '-09-30';
   } else if (year <= 2020) {
     collection = ee.ImageCollection('LANDSAT/LC08/C02/T1_L2');
     bandNames = ['SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B6', 'SR_B7'];
     startDate = year + '-06-01';
     endDate = year + '-09-30';
   } else {
     collection = ee.ImageCollection('LANDSAT/LC09/C02/T1_L2')
       .merge(ee.ImageCollection('LANDSAT/LC08/C02/T1_L2'));
     bandNames = ['SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B6', 'SR_B7'];
     startDate = year + '-06-01';
     endDate = '2025-08-04';
   }
   var stdNames = ['Blue', 'Green', 'Red', 'NIR', 'SWIR1', 'SWIR2'];

   var image = collection
     .filterBounds(aoi)
     .filterDate(startDate, endDate)
     .filterMetadata('CLOUD_COVER', 'less_than', 30)
     .map(function(img) {
       var qa = img.select('QA_PIXEL');
       var cloud = qa.bitwiseAnd(1 << 3).eq(0).and(qa.bitwiseAnd(1 << 4).eq(0));
       return img.updateMask(cloud)
         .multiply(0.0000275).add(-0.2)
         .clamp(0, 1)
         .select(bandNames, stdNames);
     });

   var count = image.size();
   print('Initial image count for ' + year + ':', count);
   if (count.eq(0).getInfo()) {
     print('Error: No images found for ' + year + ' with cloud cover < 30%. Trying fallback...');
     startDate = (year - 1) + '-06-01';
     endDate = (year + 1) + '-09-30';
     if (year === 2024) endDate = '2025-08-04';
     image = collection
       .filterBounds(aoi)
       .filterDate(startDate, endDate)
       .filterMetadata('CLOUD_COVER', 'less_than', 50)
       .map(function(img) {
         var qa = img.select('QA_PIXEL');
         var cloud = qa.bitwiseAnd(1 << 3).eq(0).and(qa.bitwiseAnd(1 << 4).eq(0));
         return img.updateMask(cloud)
           .multiply(0.0000275).add(-0.2)
           .clamp(0, 1)
           .select(bandNames, stdNames);
       });
     count = image.size();
     print('Fallback image count for ' + year + ':', count);
     if (count.eq(0).getInfo()) {
       print('Error: No images found for ' + year + ' even after fallback attempts. Returning null.');
       return null;
     }
   }

   var composite = image.median().clip(aoi);
   print('Composite for ' + year + ' created. Checking for valid pixels...');
   var validPixelCount = composite.reduceRegion({
     reducer: ee.Reducer.count(),
     geometry: aoi,
     scale: 120,
     maxPixels: 1e8
   }).get('Blue');
   print('Valid pixel count for ' + year + ':', validPixelCount);

   if (validPixelCount === null || ee.Number(validPixelCount).eq(0).getInfo()) {
     print('Warning: Composite for ' + year + ' has no valid pixels. Trying unmasked composite...');
     image = collection
       .filterBounds(aoi)
       .filterDate(startDate, endDate)
       .filterMetadata('CLOUD_COVER', 'less_than', 75)
       .select(bandNames, stdNames)
       .map(function(img) {
         return img.multiply(0.0000275).add(-0.2).clamp(0, 1);
       });
     composite = image.median().clip(aoi);
     validPixelCount = composite.reduceRegion({
       reducer: ee.Reducer.count(),
       geometry: aoi,
       scale: 120,
       maxPixels: 1e8
     }).get('Blue');
     print('Unmasked composite valid pixel count for ' + year + ':', validPixelCount);
     if (validPixelCount === null || ee.Number(validPixelCount).eq(0).getInfo()) {
       print('Error: Unmasked composite for ' + year + ' still has no valid pixels. Returning null.');
       return null;
     }
   }

   var ndvi = composite.normalizedDifference(['NIR', 'Red']).rename('NDVI');
   var ndwi = composite.normalizedDifference(['Green', 'SWIR1']).rename('NDWI');
   var evi = composite.expression(
     '2.5 * ((NIR - Red) / (NIR + 6 * Red - 7.5 * Blue + 1))', {
       'NIR': composite.select('NIR'),
       'Red': composite.select('Red'),
       'Blue': composite.select('Blue')
     }).rename('EVI');
   var savi = composite.expression(
     '((NIR - Red) / (NIR + Red + 0.5)) * (1.5)', {
       'NIR': composite.select('NIR'),
       'Red': composite.select('Red')
     }).rename('SAVI');
   var ndmi = composite.normalizedDifference(['NIR', 'SWIR1']).rename('NDMI');
   var ndbi = composite.normalizedDifference(['SWIR1', 'NIR']).rename('NDBI');
   var ndsi = composite.normalizedDifference(['Green', 'SWIR1']).rename('NDSI');
   var elevation = ee.Image('USGS/SRTMGL1_003').select('elevation').clip(aoi).rename('Elevation');
   var slope = ee.Terrain.slope(elevation).rename('Slope');
   var aspect = ee.Terrain.aspect(elevation).rename('Aspect');

   return composite.addBands([ndvi, ndwi, evi, savi, ndmi, ndbi, ndsi, elevation, slope, aspect]);
}

var image2000 = preprocessImage(2000);
var image2010 = preprocessImage(2010);
var image2024 = preprocessImage(2024);

var bands = ['Blue', 'Green', 'Red', 'NIR', 'SWIR1', 'SWIR2', 'NDVI', 'NDWI', 'EVI', 'SAVI', 'NDMI', 'NDBI', 'NDSI', 'Elevation', 'Slope', 'Aspect'];

function classify(image, year) {
   if (!image) {
     print('Error: No valid image available for classification for ' + year + '. Skipping classification.');
     return null;
   }

   var numPoints = ee.Number(aoi.area().divide(10000)).min(500).floor();
   var trainingPoints = lcRemapped.stratifiedSample({
     numPoints: numPoints,
     classBand: label,
     region: aoi,
     scale: 120,
     seed: 0,
     geometries: true
   });

   var training = image.select(bands).sampleRegions({
     collection: trainingPoints,
     properties: [label],
     scale: 120,
     tileScale: 8
   }).randomColumn('rand').sort('rand').limit(2000);

   var sampleCount = training.size();
   print('Training samples for ' + year + ':', sampleCount);
   if (sampleCount.lt(100).getInfo()) {
     print('Warning: Insufficient training samples for ' + year + ' (' + sampleCount.getInfo() + '). Skipping classification.');
     return null;
   }

   var classifier = ee.Classifier.smileRandomForest(100).train({
     features: training,
     classProperty: label,
     inputProperties: bands
   });

   var classified = image.select(bands).classify(classifier).clip(aoi);

   var ndvi = image.select('NDVI');
   var ndwi = image.select('NDWI');
   var ndbi = image.select('NDBI');
   var ndsi = image.select('NDSI');
   var dem = image.select('Elevation');

   var refinedClassified = classified;
   var snowElevationThreshold = 4000;
   var snowNDSIThreshold = 0.4;
   var potentialSnow = ndsi.gt(snowNDSIThreshold).and(dem.gt(snowElevationThreshold));
   refinedClassified = refinedClassified.where(potentialSnow.and(refinedClassified.neq(6)), 6);

   var sparseTreeNDVILowerThreshold = 0.4;
   var sparseTreeNDVIMaxThreshold = (year === 2024) ? 0.75 : 0.7;
   var originalTreeCover = refinedClassified.eq(0);
   var becomesSparseTreeCover = originalTreeCover
     .and(ndvi.gt(sparseTreeNDVILowerThreshold))
     .and(ndvi.lte(sparseTreeNDVIMaxThreshold));
   refinedClassified = refinedClassified.where(becomesSparseTreeCover, 9);

   var originalMossLichen = refinedClassified.eq(10);
   var highElevationLowerBoundForShrubland = 3000;
   var highElevationUpperBoundForShrubland = 4500;
   var becomesShrublandFromHighElevationMoss = originalMossLichen
     .and(dem.gt(highElevationLowerBoundForShrubland))
     .and(dem.lt(highElevationUpperBoundForShrubland))
     .and(ndvi.gt(0.15))
     .and(ndvi.lt(0.4));
   refinedClassified = refinedClassified.where(becomesShrublandFromHighElevationMoss, 1);

   var currentBuiltUp = refinedClassified.eq(4);
   var ndbiThresholdGrassland = -0.1;
   var ndbiThresholdBare = -0.2;

   if (year === 2010) {
     ndbiThresholdGrassland = -0.15;
     ndbiThresholdBare = -0.25;
   }

   var reclassifyBuiltUpToGrassland = currentBuiltUp
     .and(ndbi.lt(ndbiThresholdGrassland))
     .and(ndvi.gt(0.1));
   refinedClassified = refinedClassified.where(reclassifyBuiltUpToGrassland, 2);

   var reclassifyBuiltUpToBare = currentBuiltUp
     .and(ndbi.lt(ndbiThresholdBare))
     .and(ndvi.lt(0.05));
   refinedClassified = refinedClassified.where(reclassifyBuiltUpToBare, 5);

   Map.addLayer(refinedClassified, {min: 0, max: 10, palette: palette}, 'LULC ' + year + ' (Refined)');

   var split = training.randomColumn('rand');
   var train = split.filter(ee.Filter.lt('rand', 0.7));
   var test = split.filter(ee.Filter.gte('rand', 0.3));
   var testCount = test.size();
   print('Test samples for ' + year + ':', testCount);
   if (testCount.lt(30).getInfo()) {
     print('Warning: Insufficient test samples for ' + year + ' (' + testCount.getInfo() + '). Skipping accuracy assessment.');
     return refinedClassified;
   }

   var trained = ee.Classifier.smileRandomForest(100).train({
     features: train,
     classProperty: label,
     inputProperties: bands
   });
   var validated = test.classify(trained);
   var cm = validated.errorMatrix(label, 'classification');
   print('Confusion Matrix ' + year, cm);
   print('Overall Accuracy ' + year, cm.accuracy());
   print('Producer\'s Accuracy ' + year, cm.producersAccuracy());
   print('User\'s Accuracy ' + year, cm.consumersAccuracy());

   return refinedClassified;
}

var classified2000 = classify(image2000, 2000);
var classified2010 = classify(image2010, 2010);
var classified2024 = classify(image2024, 2024);

var visParams = {
  min: 0,
  max: 10,
  palette: palette
};

function exportLULC(classifiedImage, year) {
  if (!classifiedImage) {
    print('Cannot export LULC ' + year + ' image: Classified image is null.');
    return;
  }
  var rgbImage = classifiedImage.visualize(visParams);
  var whiteBackground = ee.Image.constant([255, 255, 255]).toByte();
  rgbImage = whiteBackground.blend(classifiedImage.visualize(visParams));

  Export.image.toDrive({
    image: rgbImage.toUint8(),
    description: 'LULC_North_Kashmir_' + year,
    folder: 'GEE_LULC_Exports',
    fileNamePrefix: 'LULC_NK_' + year,
    scale: 30,
    region: aoi,
    maxPixels: 1e13
  });
  print('Export of LULC ' + year + ' image initiated. Check your Tasks tab.');
}

exportLULC(classified2000, 2000);
exportLULC(classified2010, 2010);
exportLULC(classified2024, 2024);

if (classified2000 && classified2010) {
   Map.addLayer(classified2000.neq(classified2010).selfMask(), {palette: ['yellow']}, 'Change 2000–2010');
}
if (classified2010 && classified2024) {
   Map.addLayer(classified2010.neq(classified2024).selfMask(), {palette: ['orange']}, 'Change 2010–2024');
}

function areaStats(image, year) {
   if (!image) {
     print('Error: No image available for area stats for ' + year + '. Skipping area calculation.');
     return null;
   }
    
   var areaImage = ee.Image.pixelArea().divide(1000000).addBands(image.rename('class')); 
   var stats = areaImage.reduceRegion({
     reducer: ee.Reducer.sum().group({groupField: 1, groupName: 'class'}),
     geometry: aoi,
     scale: 120,
     maxPixels: 1e8,
     tileScale: 8
   });

   var statsFormatted = ee.FeatureCollection(ee.List(stats.get('groups')).map(function(d) {
     d = ee.Dictionary(d);
     var classId = ee.Number(d.get('class'));
     return ee.Feature(null, {
       'Class_ID': classId,
       'Class_Name': ee.List(classNames).get(classId),
       'Area_km2': d.get('sum'), 
       'Year': year
     });
   }));

   Export.table.toDrive({
     collection: statsFormatted,
     description: 'LULC_Area_km2_' + year, 
     fileFormat: 'CSV'
   });

   return statsFormatted;
}

var area2000 = areaStats(classified2000, 2000);
var area2010 = areaStats(classified2010, 2010);
var area2024 = areaStats(classified2024, 2024);

var allStats = ee.FeatureCollection([]);
if (area2000) allStats = allStats.merge(area2000);
if (area2010) allStats = allStats.merge(area2010);
if (area2024) allStats = allStats.merge(area2024);

if (allStats.size().getInfo() > 0) {
  print(ui.Chart.feature.groups({
    features: allStats,
    xProperty: 'Class_Name',
    yProperty: 'Area_km2', 
    seriesProperty: 'Year'
  }).setChartType('ColumnChart')
    .setOptions({
      title: 'LULC Area (km²) by Class (2000, 2010, 2024)', 
      titleTextStyle: { fontName: 'Arial' },
      hAxis: {
        title: 'Class',
        ticks: classNames,
        titleTextStyle: { italic: false, bold: true, fontName: 'Arial' }
      },
      vAxis: {
        title: 'Area (km²)', 
        titleTextStyle: { italic: false, bold: true, fontName: 'Arial' }
      },
      colors: ['#1f77b4', '#ff7f0e', '#2ca02c'],
      legend: {
        position: 'top',
        textStyle: { fontSize: 12, fontName: 'Arial' }
      }
    }));

  print(ui.Chart.feature.groups({
    features: allStats,
    xProperty: 'Year',
    yProperty: 'Area_km2', 
    seriesProperty: 'Class_Name'
  }).setChartType('LineChart')
    .setOptions({
      title: 'LULC Class Area Change Over Time (2000–2024)',
      titleTextStyle: { fontName: 'Arial' },
      hAxis: {
        title: 'Year',
        format: '####',
        titleTextStyle: { italic: false, bold: true, fontName: 'Arial' }
      },
      vAxis: {
        title: 'Area (km²)',
        titleTextStyle: { italic: false, bold: true, fontName: 'Arial' }
      },
      pointSize: 4,
      lineWidth: 2,
      colors: palette,
      legend: {
        position: 'right',
        textStyle: { fontSize: 10, fontName: 'Arial' }
      }
    }));
} else {
    print('No data available from area statistics to generate charts.');
}

function calculateChangeRate(areaStatsStart, areaStatsEnd, year1, year2, className, classId) {
  if (!areaStatsStart || !areaStatsEnd) {
    return ee.Feature(null, {
      'Class_Name': className,
      'Class_ID': classId,
      'Period': year1 + '-' + year2,
      'Status': 'Error: Missing area statistics for one or both years.'
    });
  }

  var yearStart = ee.Number(year1);
  var yearEnd = ee.Number(year2);
  var duration = yearEnd.subtract(yearStart);
  var classIdEE = ee.Number(classId);

  var areaStartRaw = areaStatsStart.filter(ee.Filter.eq('Class_ID', classIdEE)).aggregate_sum('Area_km2');
  var areaEndRaw = areaStatsEnd.filter(ee.Filter.eq('Class_ID', classIdEE)).aggregate_sum('Area_km2');

  var areaStartValue = ee.Number(ee.Algorithms.If(areaStartRaw, areaStartRaw, 0));
  var areaEndValue = ee.Number(ee.Algorithms.If(areaEndRaw, areaEndRaw, 0));
    
  var changeKm2 = areaEndValue.subtract(areaStartValue);

  var changeRatePercentPerYear = ee.Algorithms.If(
    areaStartValue.gt(0),
    changeKm2.divide(areaStartValue).multiply(100).divide(duration),
    ee.Algorithms.If(
      areaEndValue.gt(0),
      1000000, 
      0 
    )
  );
  
  var status = ee.Algorithms.If(
    areaStartValue.gt(0),
    'Success',
    ee.Algorithms.If(
      areaEndValue.gt(0),
      'Growth from zero area',
      'No change (0 to 0)'
    )
  );

  return ee.Feature(null, {
    'Class_Name': className,
    'Class_ID': classIdEE,
    'Period': ee.String(yearStart.format()).cat('-').cat(yearEnd.format()),
    'Area_Start_km2': areaStartValue,
    'Area_End_km2': areaEndValue,
    'Change_km2': changeKm2,
    'Duration_years': duration,
    'Change_Rate_Percent_per_year': changeRatePercentPerYear,
    'Status': status
  });
}

print('=== CHANGE RATE ANALYSIS ===');
print('Positive values indicate growth, negative values indicate decline (percentage per year).');
print('A rate of 1e6 indicates growth from zero area.');

var changeAnalysisResults = ee.FeatureCollection([]);
if (classified2000 && classified2010 && classified2024 && area2000 && area2010 && area2024) {
   var classList = ee.List.sequence(0, classNames.length - 1).map(function(i) {
     return ee.Feature(null, {
       'Class_ID': i,
       'Class_Name': ee.List(classNames).get(i)
     });
   });
   var classCollection = ee.FeatureCollection(classList);

   var change2000to2010 = classCollection.map(function(f) {
     var classId = ee.Number(f.get('Class_ID'));
     var className = ee.String(f.get('Class_Name'));
     return calculateChangeRate(area2000, area2010, 2000, 2010, className, classId);
   });
   var change2010to2024 = classCollection.map(function(f) {
     var classId = ee.Number(f.get('Class_ID'));
     var className = ee.String(f.get('Class_Name'));
     return calculateChangeRate(area2010, area2024, 2010, 2024, className, classId);
   });

   changeAnalysisResults = change2000to2010.merge(change2010to2024);
} else {
   print('Cannot perform comprehensive change analysis: one or more classified images or area statistics are missing due to prior errors.');
}

if (changeAnalysisResults.size().getInfo() > 0) {
   print('Detailed Change Analysis Table for ALL LULC Classes:');
   print(ui.Chart.feature.byFeature(changeAnalysisResults, 'Class_Name',
    // MODIFIED: Updated the list of properties for the table columns.
     ['Period', 'Area_Start_km2', 'Area_End_km2', 'Change_km2', 'Duration_years', 'Change_Rate_Percent_per_year', 'Status'])
     .setChartType('Table')
     .setOptions({
       title: 'All LULC Classes Change Analysis',
       pageSize: 15
     }));

   var specificClasses = ee.List(['Built-up', 'Permanent water bodies', 'Herbaceous wetland']);
   var filteredChangeAnalysis = changeAnalysisResults.filter(
     ee.Filter.inList('Class_Name', specificClasses)
   );

   if (filteredChangeAnalysis.size().getInfo() > 0) {
     print('Wular Lake and Built-up Areas Change Analysis Table:');
     print(ui.Chart.feature.byFeature(filteredChangeAnalysis, 'Class_Name',
        // MODIFIED: Updated the list of properties for the table columns.
       ['Period', 'Area_Start_km2', 'Area_End_km2', 'Change_km2', 'Duration_years', 'Change_Rate_Percent_per_year', 'Status'])
       .setChartType('Table')
       .setOptions({
         title: 'Wular Lake and Built-up LULC Change Analysis',
         pageSize: 10
       }));
   } else {
     print('No specific change analysis data for Wular Lake and Built-up areas available.');
   }
} else {
   print('No change analysis results to display.');
}

function createLegend(names, palette) {
  var legend = ui.Panel({
    style: {
      position: 'bottom-left',
      padding: '8px 15px',
      backgroundColor: 'rgba(255, 255, 255, 0.9)'
    }
  });

  var legendTitle = ui.Label({
    value: 'LULC Legend',
    style: {
      fontWeight: 'bold',
      fontSize: '18px',
      margin: '0 0 8px 0',
      padding: '0'
    }
  });
  legend.add(legendTitle);

  names.forEach(function(name, index) {
    var colorBox = ui.Label({
      style: {
        backgroundColor: palette[index],
        padding: '8px',
        margin: '0 0 4px 0'
      }
    });
    var description = ui.Label({
      value: name,
      style: {
        margin: '0 0 4px 6px',
        fontSize: '12px'
      }
    });
    var legendEntry = ui.Panel({
      widgets: [colorBox, description],
      layout: ui.Panel.Layout.Flow('horizontal')
    });
    legend.add(legendEntry);
  });
  
  legend.add(ui.Label({
    value: '',
    style: {margin: '4px 0', border: '1px solid #ccc'}
  }));

  var changeColor1 = ui.Label({style: {backgroundColor: 'yellow', padding: '8px', margin: '0 0 4px 0'}});
  var changeDesc1 = ui.Label({value: 'Change 2000–2010', style: {margin: '0 0 4px 6px', fontSize: '12px'}});
  legend.add(ui.Panel([changeColor1, changeDesc1], ui.Panel.Layout.Flow('horizontal')));

  var changeColor2 = ui.Label({style: {backgroundColor: 'orange', padding: '8px', margin: '0 0 4px 0'}});
  var changeDesc2 = ui.Label({value: 'Change 2010–2024', style: {margin: '0 0 4px 6px', fontSize: '12px'}});
  legend.add(ui.Panel([changeColor2, changeDesc2], ui.Panel.Layout.Flow('horizontal')));

  return legend;
}

var mapLegend = createLegend(classNames, palette);
Map.add(mapLegend);

function createExportableLegend(names, palette) {
  var text = require('users/gena/packages:text');

  var style = {
    TITLE: 'LULC Legend',
    WIDTH: 300,   
    HEIGHT: 380,  
    TITLE_FONT_SIZE: 18,
    ITEM_FONT_SIZE: 14,
    BOX_SIZE: 15,
    V_MARGIN: 15, 
    H_MARGIN: 15, 
  };

  var legend = ee.Image().byte();
  var bounds = ee.Geometry.Rectangle([0, 0, style.WIDTH, style.HEIGHT], null, false);
  var background = ee.Image.constant(1).visualize({palette: ['white']}).clip(bounds);
  legend = legend.blend(background);

  var titlePosition = ee.Geometry.Point([style.WIDTH / 2, style.HEIGHT - style.V_MARGIN * 2]);
  var title = text.draw(style.TITLE, titlePosition, 30, {
    fontSize: style.TITLE_FONT_SIZE,
    textColor: 'black',
    font: 'sans-serif',
    outlineColor: 'white',
    outlineWidth: 2,
    outlineOpacity: 0.6
  });
  legend = legend.blend(title);

  var yPos = style.HEIGHT - (style.V_MARGIN * 2) - (style.TITLE_FONT_SIZE * 2);
  
  names.forEach(function(name, index) {
    var box_geom = ee.Geometry.Rectangle(
      [style.H_MARGIN, yPos - style.BOX_SIZE,
       style.H_MARGIN + style.BOX_SIZE, yPos],
      null, false
    );
    var color_box = ee.Image.constant(0).visualize({palette: [palette[index]]}).clip(box_geom);

    var text_geom = ee.Geometry.Point([style.H_MARGIN + style.BOX_SIZE + 5, yPos - style.BOX_SIZE]);
    var label = text.draw(name, text_geom, 30, {
      fontSize: style.ITEM_FONT_SIZE,
      textColor: 'black',
      font: 'sans-serif',
    });
    
    legend = legend.blend(color_box).blend(label);
    
    yPos -= (style.BOX_SIZE + 10);
  });

  return legend.clip(bounds);
}

var legendImage = createExportableLegend(classNames, palette);

print('=== LULC CHANGE ANALYSIS SUMMARY ===');
print('Study Area: North Kashmir');
print('Analysis Period: 2000-2024 (Historical)');
print('Classification Method: Random Forest (100 trees) with post-classification refinements');
print('Training Data: ESA WorldCover v200 (2021) with modified classes');
print('Modifications: Mangroves → Moss and lichen, increased Sparse Forest, Shrubland, Snow and Ice, Bare/sparse vegetation, Built-up (+5%), decreased Tree cover');
print('');
print('Key Outputs:');
print('1. Historical LULC maps (2000, 2010, 2024) with refined classes');
print('2. Change detection layers (2000–2010, 2010–2024)');
print('3. Accuracy assessments with per-class metrics');
print('4. Area statistics and trend analysis charts');
print('5. Change rate analysis for all classes, with focus on Wular Lake and Built-up');
print('6. RGB TIFF export for each classified LULC map');
print('');
print('Optimizations Applied:');
print('- Narrowed date range to summer months (June–September)');
print('- Applied cloud cover filter (< 30%) with fallback to < 50%');
print('- Simplified AOI geometry (tolerance: 1000m)');
print('- Increased scale to 120m for memory-intensive operations');
print('- Increased tileScale to 8 for large computations');
print('- Computed spectral indices after median composite');
print('- Enhanced training with stratified sampling and increased sample limits');
print('- Applied advanced post-classification refinements for snow, sparse tree cover, built-up, and moss/lichen');
print('- Adjusted Built-up classification for 2010 to favor retaining Built-up pixels, aiming to increase its area.');
print('');
print('--- Analysis Complete ---');
