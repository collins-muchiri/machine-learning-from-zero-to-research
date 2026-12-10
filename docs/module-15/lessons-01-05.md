# Module 15 lessons: Computer Vision

The running example is a small image-classification problem. Core calculations use synthetic grayscale images so that every transformation is reproducible and no learner needs to download a dataset. Satellite imagery appears in the applied case study and capstone guidance, where data provenance, spatial validation and lawful use matter as much as model choice.

## Lesson 01: Image representation, colour spaces and preprocessing

### Learning objectives
Explain pixels, image dimensions, channels, bit depth, colour spaces and common preprocessing operations. Identify how a preprocessing choice changes the information available to a model.

### From a scene to an array
A digital image is a sampled representation of a scene. A grayscale image can be represented as a matrix \(I\in\mathbb{R}^{H\times W}\). A three-channel image is commonly stored as \(I\in\mathbb{R}^{H\times W\times 3}\) in height-width-channel (HWC) order, although some libraries use channel-height-width (CHW). The array shape is not a cosmetic detail: a function that expects CHW can interpret an HWC array incorrectly without necessarily raising an error.

An 8-bit unsigned integer channel stores values from 0 to 255. A common conversion to a floating-point scale is

\[
I_{\text{scaled}} = \frac{I - I_{\min}}{I_{\max}-I_{\min}}.
\]

For standard 8-bit pixels, \(I_{\min}=0\) and \(I_{\max}=255\). Do not divide every image by 255 automatically: satellite reflectance products, medical images and already-normalised arrays can use different units and ranges. Read the metadata and declare the expected scale.

RGB stores red, green and blue components. A display-oriented grayscale approximation can use Rec. 709 luminance coefficients:

\[
Y = 0.2126R + 0.7152G + 0.0722B.
\]

This formula assumes the channel values are in a compatible RGB encoding. It is not a universal replacement for radiometric calibration or conversion from sensor-specific bands. HSV separates hue, saturation and value; it can make colour-based transformations easier to reason about. Multispectral satellite imagery may contain near-infrared and short-wave infrared bands that are not visible in an ordinary RGB photograph.

### Preprocessing is part of the model
Resizing changes spatial detail. Cropping changes the field of view. Normalisation changes numerical scale. Colour conversion changes the representation. Every operation should be fitted or selected without looking at the test labels. If a dataset is grouped by site, patient, tile or acquisition date, split by that group before creating augmented or overlapping patches. Otherwise near-duplicate observations can leak across the split.

### Worked example
A red pixel is \((R,G,B)=(255,0,0)\). Its Rec. 709 grayscale value is \(0.2126(255)=54.213\). On a 0–1 scale it is approximately 0.213 after division by 255. The value is not 1/3 because human visual luminance sensitivity is not equal across the three channels.

### Lab connection
Use `normalize_image`, `rgb_to_grayscale`, `resize_nearest` and `horizontal_flip` from `module15.image_ops`. Inspect shapes and value ranges after every operation. A transformation is correct only when its output shape, range and semantic meaning are understood.

### Guided activity
Create a 2×2 RGB array with four known colours. Print its shape, convert it to grayscale with `rgb_to_grayscale`, and normalise it. Record the output shape, minimum and maximum. Explain why the channel order and expected value range must be stated.

### Knowledge check
1. What does HWC mean? 2. Why is dividing every image by 255 not always valid? 3. What information can be lost when RGB is converted to grayscale?

**Answer guidance:** HWC means height, width, channels; the source may already use reflectance units or a different range; colour differences are collapsed into one luminance value.

### Apply and continue
Use Notebook 43 to compare a synthetic image before and after resizing. Link the observed change to the capstone's image-quality and provenance checks.

## Lesson 02: Convolution and pooling

### Learning objectives
Calculate a filter response by hand, derive convolution output dimensions, explain padding and stride, and distinguish convolution from pooling.

### A local weighted calculation
A small kernel slides over an image. At each location it multiplies corresponding input and kernel entries and sums the products. Deep-learning libraries conventionally call this convolution, but most implement cross-correlation: the kernel is not spatially reversed. For one input channel and one filter,

\[
Y_{i,j}=b+\sum_{u=0}^{K_h-1}\sum_{v=0}^{K_w-1} X_{iS+u-P,\,jS+v-P}K_{u,v},
\]

where \(S\) is stride and \(P\) describes padding; positions outside the image contribute the chosen padding value, commonly zero. With multiple channels, sum over the input-channel index as well. A learned filter is not a hand-coded edge detector forever: training updates its weights from the task loss.

For dilation 1, the output height and width are

\[
H_{out}=\left\lfloor\frac{H+2P-K_h}{S}\right\rfloor+1,
\quad
W_{out}=\left\lfloor\frac{W+2P-K_w}{S}\right\rfloor+1.
\]

“Valid” padding uses no added pixels. “Same” padding is a shape convention that usually preserves the spatial size when stride is 1; for even kernels or larger strides, padding may be asymmetric and output rounding matters.

### Pooling
Max pooling takes the maximum value within each window; average pooling takes the mean. Pooling reduces spatial dimensions and can make a representation less sensitive to small shifts. It also discards location detail. Modern architectures may instead use strided convolutions or attention-based downsampling.

### Worked example
For the image patch \(\begin{bmatrix}1&2\\3&4\end{bmatrix}\) and an all-ones 2-by-2 kernel, the response is \(1+2+3+4=10\). If the kernel is \(\begin{bmatrix}1&0\\0&-1\end{bmatrix}\), the response is \(1-4=-3\). The filter therefore measures a particular local contrast, not a class label.

### Lab connection
`conv2d` provides a transparent single-filter cross-correlation and `max_pool2d` provides max pooling. Compare `valid` and `same` padding and calculate the expected output shape before running the function.

### Guided activity
By hand, apply the kernel `[[1,0],[0,-1]]` to the patch `[[2,3],[5,7]]`. Then calculate the output size for a 10×10 image, 3×3 kernel, stride 2 and valid padding.

### Knowledge check
1. Why is the operation in many libraries technically cross-correlation? 2. What does stride change? 3. What information can max pooling discard?

**Answer guidance:** The kernel is not reversed; stride changes the sampling step and output size; max pooling can remove exact locations and smaller responses.

### Apply and continue
In Notebook 44, compare valid and same padding. Before running the cell, predict the output shape and then explain any difference.

## Lesson 03: CNN architectures and receptive fields

### Learning objectives
Describe feature maps, channels, nonlinear blocks, downsampling, parameter sharing and receptive fields. Calculate how a stack of layers changes spatial context.

A convolutional neural network (CNN) applies shared filters over spatial locations. Sharing means the same filter detects a pattern wherever it appears. A convolutional layer maps an input with \(C_{in}\) channels to \(C_{out}\) feature maps. Its parameter count, including one bias per output channel, is

\[
C_{out}(C_{in}K_hK_w+1).
\]

This is much smaller than assigning an unrelated dense weight to every output location. A typical block combines convolution, a nonlinearity such as ReLU, and optionally normalisation or downsampling. Early layers often respond to local edges or colour contrasts; deeper layers can represent combinations of shapes and semantic parts. These are useful intuitions, not fixed interpretations of every learned filter.

The receptive field is the region of the input that can influence one activation. Let \(r_l\) be receptive-field size and \(j_l\) the spacing, in input pixels, between adjacent positions at layer \(l\). With kernel \(k_l\) and stride \(s_l\),

\[
r_l=r_{l-1}+(k_l-1)j_{l-1},\qquad j_l=j_{l-1}s_l,
\]

starting with \(r_0=j_0=1\). Two stride-one 3-by-3 convolutions therefore have a 5-by-5 receptive field: first 3, then \(3+2=5\). Striding increases the spacing between later positions.

### Architecture choices
LeNet-style networks establish the convolution/pooling pattern. VGG-style stacks use repeated small kernels. Residual networks add skip connections to ease optimisation of deeper models. Efficient families balance accuracy against parameter count, memory and latency. Architecture comparisons must hold the data split and evaluation protocol constant.

### Worked example
A 3-by-3 convolution followed by a 2-by-2 pooling operation with stride 2 has receptive field 4 and jump 2: convolution gives \(r=3,j=1\); pooling gives \(r=3+(2-1)1=4,j=2\). A later 3-by-3 convolution expands it to \(r=4+2(2)=8\).

### Guided activity
Calculate the parameter count for a 3×3 convolution with 8 input channels, 16 output channels and one bias per output channel. Then calculate the receptive field of two 3×3 stride-one layers.

### Knowledge check
1. Why does parameter sharing reduce parameters? 2. What does receptive field measure? 3. Does a deeper feature necessarily have a simple human-readable meaning?

**Answer guidance:** The same kernel weights are reused at every position; receptive field is the input region that can influence one activation; learned features are not guaranteed to have a single interpretable meaning.

### Apply and continue
Draw a two-block CNN and label the channel count, spatial size and receptive field after each block.

## Lesson 04: Transfer learning and fine-tuning

### Learning objectives
Explain pretraining, feature extraction, freezing, fine-tuning and domain shift. Design a leakage-safe transfer-learning experiment.

Transfer learning reuses parameters or representations learned on a source task. In feature extraction, the pretrained backbone is held fixed and a new task head is trained. In fine-tuning, some or all backbone weights are updated using target-task data. A common progression is to train the head first, unfreeze selected later layers, then use a smaller learning rate for the backbone than for the new head.

Pretraining helps when source and target data share useful structure. It can hurt when the source domain is very different, labels encode incompatible concepts, or the source model carries unwanted biases. A model trained on everyday RGB photos may not transfer cleanly to multispectral imagery, low-resolution satellite tiles or medical scans. Input channel count and normalisation must match the pretrained model's expectations; adapting a first convolution is a modelling decision, not a silent reshape.

The validation set selects hyperparameters and fine-tuning depth. The test set is used once for final reporting. Augmentation must be applied to training samples only. For imagery collected from multiple locations, group the split by location or acquisition region so that neighbouring tiles do not appear in both training and test sets.

### Worked example
Suppose a pretrained backbone has 20 million parameters and a new two-class head has 2,000. Freezing the backbone means only the 2,000 head parameters are updated. Fine-tuning the last two blocks increases the number of trainable parameters while preserving earlier generic features. The best choice depends on validation evidence and resource constraints, not a universal rule.

### Practical workflow
Record the pretrained model name, checkpoint version, source training data, licence, preprocessing, trainable layers, learning rates, random seed and split identifiers. Include the baseline trained from scratch when feasible. If the source checkpoint or its training-data terms are unclear, do not assume that redistribution or commercial use is permitted.

### Guided activity
Design a split for 500 images collected from five locations. State which locations belong to training, validation and test, and explain how you would prevent neighbouring tiles from crossing partitions.

### Knowledge check
1. What is frozen during feature extraction? 2. Why might a pretrained RGB model fail on multispectral imagery? 3. Which split should guide fine-tuning choices?

**Answer guidance:** The backbone parameters are held fixed while a new head is trained; bands and preprocessing may differ from the checkpoint's inputs; validation data guide model and hyperparameter choices, while test data remain reserved.

### Apply and continue
Prepare a model-card note naming the checkpoint, licence, preprocessing, trainable layers, data split and known domain differences.

## Lesson 05: Image classification

### Learning objectives
Define image-level labels, calculate softmax probabilities and cross-entropy, and interpret class-wise evaluation.

Image classification assigns one or more labels to an entire image. A single-label classifier produces logits \(z_1,\ldots,z_C\). Softmax converts them to a probability distribution:

\[
p_c=\frac{e^{z_c}}{\sum_{j=1}^{C}e^{z_j}}.
\]

For true class \(y\), categorical cross-entropy is \(L=-\log p_y\). In a batch of \(N\) examples, the mean loss is \(-N^{-1}\sum_i\log p_{i,y_i}\). Compute this stably using log-sum-exp rather than directly exponentiating very large logits. Multi-label classification is different: each class is usually modelled with an independent sigmoid and binary cross-entropy.

Accuracy can conceal failures on rare classes. Report a confusion matrix, per-class precision and recall, macro-F1, and balanced accuracy where relevant. For imbalanced land-cover classes, macro-averaged metrics make each class contribute equally, while weighted averages reflect class frequencies. Probability calibration matters when scores trigger human review or operational decisions.

### Worked example
For logits \((2,1,0)\), subtracting the maximum gives \((0,-1,-2)\). The softmax denominator is \(1+e^{-1}+e^{-2}\approx1.503\). Probabilities are approximately \((0.665,0.245,0.090)\). If the true class is the second class, its loss is \(-\log(0.245)\approx1.407\).

### Guided activity
For logits (3,1,0), subtract the maximum, calculate the three exponentials approximately, normalise them and identify the predicted class. Then explain why accuracy alone can hide a rare-class failure.

### Knowledge check
1. When is softmax appropriate? 2. What does cross-entropy penalise? 3. Why report macro-F1 for imbalanced classes?

**Answer guidance:** Softmax is used for mutually exclusive classes; cross-entropy penalises low probability assigned to the observed class; macro-F1 gives each class equal weight in the average.

### Apply and continue
In Notebook 45, interpret a confusion matrix by class. State which error type matters most for the stated review task and why.
