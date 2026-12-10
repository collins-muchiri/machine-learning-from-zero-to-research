# Module 15 exercises and full solutions

Attempt each question before reading the solution.

## Foundation exercises

1. A 12-bit sensor stores values from 0 to 4095. Normalise value 2048. **Solution:** 2048/4095≈0.5001. Use the declared 12-bit range rather than assuming 8-bit imagery.
2. Calculate Rec. 709 luminance for RGB=(0,255,0). **Solution:** 0.7152×255=182.376.
3. An 18×18 image uses a 3×3 kernel, stride 2 and valid padding. **Solution:** floor((18−3)/2)+1=8, hence 8×8.
4. A convolution maps 3 channels to 8 channels using 5×5 kernels and one bias per output channel. **Solution:** 8(3×5×5+1)=608 parameters.
## Applied exercises

5. Two 3×3 stride-one convolutions are followed by 2×2 pooling with stride 2. **Solution:** Start r=1,j=1. Convolutions give r=3 then 5. Pooling gives r=6,j=2.
6. A pretrained RGB network is applied to four-band imagery. Is changing only the input shape enough? **Solution:** No. Adapt or reinitialise the first layer, define band semantics and preprocessing, and validate transfer assumptions.
7. Box A area 20, box B area 18, intersection 10. **Solution:** Union=20+18−10=28; IoU=10/28≈0.357.
8. A segmentation class has TP=40, FP=10 and FN=20. **Solution:** IoU=40/70≈0.571.
## Critical reasoning exercises

9. The same source image is in training and a flipped copy is in test. **Solution:** The split is not independent. Group all variants of one source into the same partition.
10. Image size 128×128, patch size 8. **Solution:** 16×16=256 patches; 256²=65,536 attention score entries per head.
11. A random pixel split scores highly but accuracy falls in a new county. **Solution:** Neighbouring pixels or tiles may have leaked, and the county may differ by season, sensor or land cover. Hold out geographic blocks and report region-wise metrics.
12. A flood detector marks a settlement as flooded. **Solution:** Verify acquisition date, georegistration, clouds and confounders, model validation domain and independent field evidence. A trained analyst must review; do not automate household eligibility or damage decisions.

## Practical challenge

Using a small permitted image dataset or synthetic fixture, document the image layout and range, calculate one convolution output, compare a baseline with one model, report class-wise metrics, and test one plausible shift. Explain one error and one condition that would suspend use.
