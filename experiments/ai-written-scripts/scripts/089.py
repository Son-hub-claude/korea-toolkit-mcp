# packages: scikit-image numpy
# task: segment and measure objects in an image
import numpy as np
from skimage import color, data, exposure, feature, filters, io, measure, morphology, segmentation, util

image = data.coins()
edges = feature.canny(image, sigma=2)
threshold = filters.threshold_otsu(image)
binary = image > threshold
binary = morphology.closing(binary, morphology.disk(3))
binary = morphology.remove_small_objects(binary, min_size=200)
cleared = segmentation.clear_border(binary)

labels = measure.label(cleared)
props = measure.regionprops_table(labels, intensity_image=image,
                                  properties=("label", "area", "eccentricity", "mean_intensity"))

print("threshold:", threshold)
print("objects:", labels.max())
for i in range(min(5, len(props["label"]))):
    print(props["label"][i], props["area"][i], round(props["mean_intensity"][i], 1))

equalized = exposure.equalize_adapthist(image, clip_limit=0.03)
overlay = color.label2rgb(labels, image=image, bg_label=0)
io.imsave("overlay.png", util.img_as_ubyte(overlay))
io.imsave("edges.png", util.img_as_ubyte(edges))
io.imsave("equalized.png", util.img_as_ubyte(equalized))
print(np.round(equalized.mean(), 3), "done")
