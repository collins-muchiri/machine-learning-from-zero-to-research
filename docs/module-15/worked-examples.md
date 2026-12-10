# Module 15 worked examples

1. **Normalising an 8-bit pixel.** A channel value of 192 on a 0–255 scale becomes 192/255≈0.753. The denominator is the declared representable range, not the maximum observed in the current image.
2. **RGB to luminance.** For RGB=(100,150,200), Rec. 709 luminance is 0.2126(100)+0.7152(150)+0.0722(200)=142.98. This display-oriented conversion does not recover a physical reflectance spectrum.
3. **Convolution by hand.** For patch [[1,2],[3,4]] and kernel [[1,0],[0,-1]], cross-correlation is 1−4=−3. Reversing the kernel gives a different number.
4. **Output shape.** An 18×18 input with a 3×3 kernel, stride 2 and valid padding produces floor((18−3)/2)+1=8 positions per dimension, so output is 8×8.
5. **Receptive field.** Two 3×3 stride-one convolutions have receptive field 5. A later 3×3 convolution after a stride-two layer expands receptive field by four original input pixels because the jump between positions is two.
6. **Convolution parameters.** 16 input channels, 32 output channels and 3×3 filters have 32(16×3×3+1)=4,640 parameters with one bias per output channel.
7. **Cross-entropy.** If correct-class probability is 0.2, loss is −ln(0.2)≈1.609. A probability of 0.8 gives −ln(0.8)≈0.223.
8. **Box IoU.** Two 2×2 boxes overlapping in a 1×1 square have union 4+4−1=7, so IoU=1/7≈0.143.
9. **Segmentation IoU.** TP=12, FP=3 and FN=5 gives IoU=12/(12+3+5)=0.60.
10. **ViT patches.** A 224×224 image divided into 16×16 patches produces 196 tokens. One attention head forms 196²=38,416 pairwise score entries.
