# Module 15 worked examples

The examples use small values so each operation can be checked by hand. They explain a method; they are not benchmark results or evidence of real-world accuracy.

## Example 1: Normalising a sensor value

A 12-bit unsigned sensor value ranges from 0 to 4095. A recorded pixel value is 2048. For min-max scaling over the declared range:

\[
x_{\mathrm{scaled}}=\frac{x-x_{\min}}{x_{\max}-x_{\min}}
=\frac{2048-0}{4095-0}
\approx0.5001.
\]

The value is close to one half of the representable range. The denominator comes from the sensor's declared range, not the maximum value observed in this particular image.

## Example 2: RGB to display luminance

For RGB=(100,150,200), apply the Rec. 709 luminance weights:

\[
Y=0.2126(100)+0.7152(150)+0.0722(200).
\]

The three contributions are 21.26, 107.28 and 14.44, so \(Y=142.98\). This display-oriented conversion combines three colour channels into one value. It does not recover a physical reflectance spectrum or replace sensor calibration.

## Example 3: Cross-correlation by hand

Take image patch

\[
X=\begin{bmatrix}1&2\\3&4\end{bmatrix}
\]

and kernel

\[
K=\begin{bmatrix}1&0\\0&-1\end{bmatrix}.
\]

Multiply corresponding positions and add:

\[
(1)(1)+(2)(0)+(3)(0)+(4)(-1)=1-4=-3.
\]

The response is -3. It indicates a negative weighted contrast for this filter at this location; it is not itself a class label. The kernel is not flipped in the common deep-learning cross-correlation convention.

## Example 4: Convolution output dimensions

An 18×18 image uses a 3×3 kernel, stride 2 and valid padding. There is no added border, so each output dimension is:

\[
\left\lfloor\frac{18-3}{2}\right\rfloor+1
=\left\lfloor7.5\right\rfloor+1=8.
\]

The output is 8×8 for one input channel and one filter. The floor matters because the kernel must fit completely at each sampled position.

## Example 5: Receptive field through layers

Start with receptive field \(r_0=1\) and jump \(j_0=1\). For a 3×3 stride-one convolution:

\[
r_1=1+(3-1)(1)=3,\qquad j_1=1.
\]

A second 3×3 stride-one convolution gives:

\[
r_2=3+(3-1)(1)=5.
\]

An output unit after these two layers can therefore depend on a 5×5 region of the original image. The receptive field describes possible influence, not a guarantee that every pixel in the region has equal learned importance.

## Example 6: Convolution parameter count

A layer has 16 input channels, 32 output channels, 3×3 kernels and one bias per output channel. Each output channel has \(16\times3\times3=144\) kernel weights and one bias. The total is:

\[
32(144+1)=32(145)=4,640.
\]

This count does not multiply by image height and width because the same kernel parameters are shared across spatial positions.

## Example 7: Categorical cross-entropy

Suppose a classifier assigns probabilities (0.665, 0.245, 0.090) and the true class is the second class. The single-example cross-entropy is:

\[
L=-\ln(0.245)\approx1.407.
\]

The loss is larger when the model assigns less probability to the correct class. It does not by itself explain which other classes were confused; inspect a confusion matrix and per-class measures as well.

## Example 8: Bounding-box intersection-over-union

Let A=[0,0,4,5] and B=[2,1,6,4]. Their intersection has width \(4-2=2\) and height \(4-1=3\), so intersection area is \(2\times3=6\). Areas are 20 and 12. Therefore:

\[
\operatorname{IoU}=\frac{6}{20+12-6}
=\frac{6}{26}\approx0.231.
\]

IoU measures geometric overlap. Detection evaluation also needs a matching rule, class agreement, confidence ordering and a declared threshold.

## Example 9: Segmentation intersection-over-union

For one class, suppose TP=12, FP=3 and FN=5:

\[
\operatorname{IoU}=\frac{TP}{TP+FP+FN}
=\frac{12}{12+3+5}
=\frac{12}{20}=0.60.
\]

The class IoU is 0.60. If several classes are present, mean IoU averages the class-specific values under a stated absent-class convention. Pixel accuracy can be high even when a rare class has poor IoU.

## Example 10: Vision-transformer patch count

A 128×128 image is divided into non-overlapping 8×8 patches. There are \(128/8=16\) patches along each side, so:

\[
N=16\times16=256.
\]

One dense attention head forms \(256^2=65,536\) pairwise score entries per image and layer. This quadratic growth helps explain why smaller patches increase memory and computation.
