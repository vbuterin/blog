[title]: <> (What AI math is like: a look into the sub-n-log-n multiplication algorithm)
[date]: <> (2026/12/07)
[category]: <> (general)
[pandoc]: <> (--mathjax)

Recently, AI has made a significant number of algorithmic discoveries: [sub-n-log-n integer multiplication](https://github.com/openai/math/tree/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026), [matrix multiplication in O(n<sup>9/4</sup>)](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/README.md), [disproving the exponential time hypothesis](https://openai.com/index/building-scientific-understanding-with-academic-communities/), a [quantum quasi-polynomial attack on lattices](https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/), and there are reports of more cryptographic attacks soon to come. As of the time of this writing, the most-feared is a rumored O(n<sup>1/3</sup>) attack on elliptic curves, which would move some existing real-world cryptography deployments into the realm of (albeit very very expensive) practical attackability. However, most - but not all - of the results appear “galactic” - impressive asymptotic runtimes, but with constant factors so large that they do not matter at any practical sizes.

**This article will describe in detail one of the above results - specifically, how sub-n-log-n multiplication works**. The goal of this is not to gain any direct value from a particular multiplication algorithm that is galactic and in any case [already not optimal](https://binaryverseai.com/fft-complexity-openai-proof/). Rather, it’s to shine a light on some deeper questions that the above results have caused many of us to start pondering:

* What is AI math like? What _kind_ of algorithms are the AIs coming up with?
* Where does the galacticness come from?
* What does this imply about advancements that AI will bring in the future? Where might the ceilings be?

## Sub n-log-n multiplication, at a high level

To understand sub-n-log-n multiplication, we need to first understand the “classic”, quite elegant, <span data-type="inlineMath" data-latex="O(n * log(n)^{1+\epsilon})" data-display="no" data-evaluate="no">$O(n * log(n)^{1+\epsilon})$</span> algorithm for multiplying two integers. Here is how it works:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1272 736" width="1272" height="736" class="svg-scope-1izh3dk">
<title>1234 times 5678 by an 8-point FFT mod 337</title>
<desc>Base-10 digits of 1234 and 5678 on 8 wires (high-order digit on the left), a radix-2 FFT mod 337 of each, pointwise products, an inverse FFT giving the convolution 0 5 16 34 60 61 52 32, then column-by-column carries giving 07006652. One butterfly is expanded as a row vector times a 2 by 2 matrix.</desc>
<style>.svg-scope-1izh3dk text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-1izh3dk .big { font-size: 27px; font-weight: 700 }
.svg-scope-1izh3dk .val { font-size: 11.5px; font-weight: 600 }
.svg-scope-1izh3dk .valbold { font-size: 13px; font-weight: 700 }
.svg-scope-1izh3dk .tw { font-size: 10px; font-weight: 700 }
.svg-scope-1izh3dk .op { font-size: 14px; font-weight: 700 }
.svg-scope-1izh3dk .carry { font-size: 11.5px; font-weight: 700 }
.svg-scope-1izh3dk .boxlab { font-size: 12.5px; font-weight: 700 }
.svg-scope-1izh3dk .eq { font-size: 16px; font-weight: 600; fill: #2C2C2A }</style>
<rect width="1272" height="736" fill="#FFFFFF"/>
<line x1="302.5" y1="44.0" x2="256.0" y2="83.0" stroke="#3B82F6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="319.5" y1="44.0" x2="304.0" y2="83.0" stroke="#3B82F6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="336.5" y1="44.0" x2="352.0" y2="83.0" stroke="#3B82F6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="353.5" y1="44.0" x2="400.0" y2="83.0" stroke="#3B82F6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="752.5" y1="44.0" x2="706.0" y2="83.0" stroke="#8B5CF6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="769.5" y1="44.0" x2="754.0" y2="83.0" stroke="#8B5CF6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="786.5" y1="44.0" x2="802.0" y2="83.0" stroke="#8B5CF6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="803.5" y1="44.0" x2="850.0" y2="83.0" stroke="#8B5CF6" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="400.0" y1="101.0" x2="400.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="208.0" y1="101.0" x2="208.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="400.0" y1="101.0" x2="208.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="208.0" y1="101.0" x2="400.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="352.0" y1="101.0" x2="352.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="160.0" y1="101.0" x2="160.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="352.0" y1="101.0" x2="160.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="160.0" y1="101.0" x2="352.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="304.0" y1="101.0" x2="304.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="112.0" y1="101.0" x2="112.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="304.0" y1="101.0" x2="112.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="112.0" y1="101.0" x2="304.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="256.0" y1="101.0" x2="256.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="64.0" y1="101.0" x2="64.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="256.0" y1="101.0" x2="64.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="64.0" y1="101.0" x2="256.0" y2="137.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="400.0" y1="155.0" x2="400.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="304.0" y1="155.0" x2="304.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="400.0" y1="155.0" x2="304.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="304.0" y1="155.0" x2="400.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="352.0" y1="155.0" x2="352.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="256.0" y1="155.0" x2="256.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="352.0" y1="155.0" x2="256.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="256.0" y1="155.0" x2="352.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="208.0" y1="155.0" x2="208.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="112.0" y1="155.0" x2="112.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="208.0" y1="155.0" x2="112.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="112.0" y1="155.0" x2="208.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="160.0" y1="155.0" x2="160.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="64.0" y1="155.0" x2="64.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="160.0" y1="155.0" x2="64.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="64.0" y1="155.0" x2="160.0" y2="191.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="400.0" y1="209.0" x2="400.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="352.0" y1="209.0" x2="352.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="400.0" y1="209.0" x2="352.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="352.0" y1="209.0" x2="400.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="304.0" y1="209.0" x2="304.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="256.0" y1="209.0" x2="256.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="304.0" y1="209.0" x2="256.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="256.0" y1="209.0" x2="304.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="208.0" y1="209.0" x2="208.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="160.0" y1="209.0" x2="160.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="208.0" y1="209.0" x2="160.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="160.0" y1="209.0" x2="208.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="112.0" y1="209.0" x2="112.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="64.0" y1="209.0" x2="64.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="112.0" y1="209.0" x2="64.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="64.0" y1="209.0" x2="112.0" y2="245.0" stroke="#3B82F6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="850.0" y1="101.0" x2="850.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="658.0" y1="101.0" x2="658.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="850.0" y1="101.0" x2="658.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="658.0" y1="101.0" x2="850.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="802.0" y1="101.0" x2="802.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="610.0" y1="101.0" x2="610.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="802.0" y1="101.0" x2="610.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="610.0" y1="101.0" x2="802.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="754.0" y1="101.0" x2="754.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="562.0" y1="101.0" x2="562.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="754.0" y1="101.0" x2="562.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="562.0" y1="101.0" x2="754.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="706.0" y1="101.0" x2="706.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="514.0" y1="101.0" x2="514.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="706.0" y1="101.0" x2="514.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="514.0" y1="101.0" x2="706.0" y2="137.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="850.0" y1="155.0" x2="850.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="754.0" y1="155.0" x2="754.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="850.0" y1="155.0" x2="754.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="754.0" y1="155.0" x2="850.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="658.0" y1="155.0" x2="658.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="562.0" y1="155.0" x2="562.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="658.0" y1="155.0" x2="562.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="562.0" y1="155.0" x2="658.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="610.0" y1="155.0" x2="610.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="514.0" y1="155.0" x2="514.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="610.0" y1="155.0" x2="514.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="514.0" y1="155.0" x2="610.0" y2="191.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="850.0" y1="209.0" x2="850.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="802.0" y1="209.0" x2="802.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="850.0" y1="209.0" x2="802.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="802.0" y1="209.0" x2="850.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="754.0" y1="209.0" x2="754.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="706.0" y1="209.0" x2="706.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="754.0" y1="209.0" x2="706.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="706.0" y1="209.0" x2="754.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="658.0" y1="209.0" x2="658.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="610.0" y1="209.0" x2="610.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="658.0" y1="209.0" x2="610.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="610.0" y1="209.0" x2="658.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="562.0" y1="209.0" x2="562.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="514.0" y1="209.0" x2="514.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="562.0" y1="209.0" x2="514.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="514.0" y1="209.0" x2="562.0" y2="245.0" stroke="#8B5CF6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<rect x="36.0" y="71.0" width="392.0" height="200.0" rx="9" fill="#EFF6FF" fill-opacity="0.45" stroke="#3B82F6" stroke-width="1.8" stroke-dasharray="0.1 5.5" stroke-linecap="round"/>
<rect x="486.0" y="71.0" width="392.0" height="200.0" rx="9" fill="#F5F3FF" fill-opacity="0.45" stroke="#8B5CF6" stroke-width="1.8" stroke-dasharray="0.1 5.5" stroke-linecap="round"/>
<line x1="400.0" y1="263.0" x2="625.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="850.0" y1="263.0" x2="625.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="352.0" y1="263.0" x2="577.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="802.0" y1="263.0" x2="577.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="304.0" y1="263.0" x2="529.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="754.0" y1="263.0" x2="529.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="256.0" y1="263.0" x2="481.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="706.0" y1="263.0" x2="481.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="208.0" y1="263.0" x2="433.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="658.0" y1="263.0" x2="433.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="160.0" y1="263.0" x2="385.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="610.0" y1="263.0" x2="385.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="112.0" y1="263.0" x2="337.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="562.0" y1="263.0" x2="337.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="64.0" y1="263.0" x2="289.0" y2="306.0" stroke="#3B82F6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="514.0" y1="263.0" x2="289.0" y2="306.0" stroke="#8B5CF6" stroke-width="1.1" stroke-linecap="round" opacity="0.8"/>
<line x1="625.0" y1="326.0" x2="625.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="326.0" x2="577.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="326.0" x2="529.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="326.0" x2="481.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="326.0" x2="433.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="326.0" x2="385.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="326.0" x2="337.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="326.0" x2="289.0" y2="353.0" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="371.0" x2="625.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="371.0" x2="577.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="371.0" x2="577.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="371.0" x2="625.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="371.0" x2="529.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="371.0" x2="481.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="371.0" x2="481.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="371.0" x2="529.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="371.0" x2="433.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="371.0" x2="385.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="371.0" x2="385.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="371.0" x2="433.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="371.0" x2="337.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="371.0" x2="289.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="371.0" x2="289.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="371.0" x2="337.0" y2="407.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="425.0" x2="625.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="425.0" x2="529.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="425.0" x2="529.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="425.0" x2="625.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="425.0" x2="577.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="425.0" x2="481.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="425.0" x2="481.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="425.0" x2="577.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="425.0" x2="433.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="425.0" x2="337.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="425.0" x2="337.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="425.0" x2="433.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="425.0" x2="385.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="425.0" x2="289.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="425.0" x2="289.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="425.0" x2="385.0" y2="461.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="479.0" x2="625.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="479.0" x2="433.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="479.0" x2="433.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="479.0" x2="625.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="479.0" x2="577.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="479.0" x2="385.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="479.0" x2="385.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="479.0" x2="577.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="479.0" x2="529.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="479.0" x2="337.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="479.0" x2="337.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="479.0" x2="529.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="479.0" x2="481.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="479.0" x2="289.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="479.0" x2="289.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="479.0" x2="481.0" y2="515.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="533.0" x2="625.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="533.0" x2="577.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="533.0" x2="529.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="533.0" x2="481.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="533.0" x2="433.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="533.0" x2="385.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="533.0" x2="337.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="533.0" x2="289.0" y2="555.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<rect x="261.0" y="341.0" width="392.0" height="240.0" rx="9" fill="#F0FDFA" fill-opacity="0.45" stroke="#14B8A6" stroke-width="1.8" stroke-dasharray="0.1 5.5" stroke-linecap="round"/>
<line x1="625.0" y1="573.0" x2="625.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="642.0" x2="625.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="573.0" x2="577.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="642.0" x2="577.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="573.0" x2="529.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="642.0" x2="529.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="573.0" x2="481.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="642.0" x2="481.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="573.0" x2="433.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="642.0" x2="433.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="573.0" x2="385.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="642.0" x2="385.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="573.0" x2="337.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="642.0" x2="337.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="573.0" x2="289.0" y2="626.0" stroke="#14B8A6" stroke-width="1.15" stroke-linecap="round" opacity="1.0"/>
<line x1="289.0" y1="642.0" x2="289.0" y2="659.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="337.0" y1="677.0" x2="430.0" y2="700.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="385.0" y1="677.0" x2="447.0" y2="700.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="433.0" y1="677.0" x2="464.0" y2="700.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="481.0" y1="677.0" x2="481.0" y2="700.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="529.0" y1="677.0" x2="498.0" y2="700.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="577.0" y1="677.0" x2="515.0" y2="700.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<line x1="625.0" y1="677.0" x2="532.0" y2="700.0" stroke="#22C55E" stroke-width="1.3" stroke-linecap="round" opacity="1.0"/>
<rect x="930" y="129.0" width="322" height="88" rx="10" fill="#FDF2F8" stroke="#DB2777" stroke-width="1.4"/>
<line x1="802.0" y1="155.0" x2="802.0" y2="191.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round" opacity="1.0"/>
<line x1="706.0" y1="155.0" x2="706.0" y2="191.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round" opacity="1.0"/>
<line x1="802.0" y1="155.0" x2="706.0" y2="191.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round" opacity="1.0"/>
<line x1="706.0" y1="155.0" x2="802.0" y2="191.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round" opacity="1.0"/>
<path d="M612.0 628.0 Q606.0 626.0 595.0 612.0" fill="none" stroke="#E11D48" stroke-width="1.3"/>
<path d="M564.0 628.0 Q558.0 626.0 547.0 612.0" fill="none" stroke="#E11D48" stroke-width="1.3"/>
<path d="M516.0 628.0 Q510.0 626.0 499.0 612.0" fill="none" stroke="#E11D48" stroke-width="1.3"/>
<path d="M468.0 628.0 Q462.0 626.0 451.0 612.0" fill="none" stroke="#E11D48" stroke-width="1.3"/>
<path d="M420.0 628.0 Q414.0 626.0 403.0 612.0" fill="none" stroke="#E11D48" stroke-width="1.3"/>
<path d="M372.0 628.0 Q366.0 626.0 355.0 612.0" fill="none" stroke="#E11D48" stroke-width="1.3"/>
<path d="M324.0 628.0 Q318.0 626.0 307.0 612.0" fill="none" stroke="#E11D48" stroke-width="1.3"/>
<circle cx="754.0" cy="173.0" r="11" fill="none" stroke="#DB2777" stroke-width="1.5"/>
<line x1="765.0" y1="173.0" x2="930.0" y2="173.0" stroke="#DB2777" stroke-width="1.4" stroke-linecap="round" opacity="1.0"/>
<text x="302.5" y="38.0" class="big" text-anchor="middle" style="fill:#1D4ED8">1</text>
<text x="319.5" y="38.0" class="big" text-anchor="middle" style="fill:#1D4ED8">2</text>
<text x="336.5" y="38.0" class="big" text-anchor="middle" style="fill:#1D4ED8">3</text>
<text x="353.5" y="38.0" class="big" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="385.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="400.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="337.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="352.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">3</text>
<rect x="289.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="304.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">2</text>
<rect x="241.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="256.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="193.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="208.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">0</text>
<rect x="145.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="160.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">0</text>
<rect x="97.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="112.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">0</text>
<rect x="49.0" y="84.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="64.0" y="96.0" class="val" text-anchor="middle" style="fill:#1D4ED8">0</text>
<text x="752.5" y="38.0" class="big" text-anchor="middle" style="fill:#6D28D9">5</text>
<text x="769.5" y="38.0" class="big" text-anchor="middle" style="fill:#6D28D9">6</text>
<text x="786.5" y="38.0" class="big" text-anchor="middle" style="fill:#6D28D9">7</text>
<text x="803.5" y="38.0" class="big" text-anchor="middle" style="fill:#6D28D9">8</text>
<rect x="835.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="850.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">8</text>
<rect x="787.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="802.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">7</text>
<rect x="739.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="754.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">6</text>
<rect x="691.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="706.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">5</text>
<rect x="643.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="658.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">0</text>
<rect x="595.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="610.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">0</text>
<rect x="547.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="562.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">0</text>
<rect x="499.0" y="84.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="514.0" y="96.0" class="val" text-anchor="middle" style="fill:#6D28D9">0</text>
<text x="164.0" y="128.0" class="tw" text-anchor="start" style="fill:#EA580C">×85</text>
<text x="116.0" y="128.0" class="tw" text-anchor="start" style="fill:#EA580C">×148</text>
<text x="68.0" y="128.0" class="tw" text-anchor="start" style="fill:#EA580C">×111</text>
<rect x="385.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="400.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="337.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="352.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">3</text>
<rect x="289.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="304.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">2</text>
<rect x="241.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="256.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="193.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="208.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="145.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="160.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">255</text>
<rect x="97.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="112.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">296</text>
<rect x="49.0" y="138.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="64.0" y="150.0" class="val" text-anchor="middle" style="fill:#1D4ED8">111</text>
<text x="260.0" y="182.0" class="tw" text-anchor="start" style="fill:#EA580C">×148</text>
<text x="68.0" y="182.0" class="tw" text-anchor="start" style="fill:#EA580C">×148</text>
<rect x="385.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="400.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">6</text>
<rect x="337.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="352.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="289.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="304.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">2</text>
<rect x="241.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="256.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">296</text>
<rect x="193.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="208.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">300</text>
<rect x="145.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="160.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">29</text>
<rect x="97.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="112.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">45</text>
<rect x="49.0" y="192.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="64.0" y="204.0" class="val" text-anchor="middle" style="fill:#1D4ED8">81</text>
<rect x="385.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="400.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">10</text>
<rect x="337.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="352.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">2</text>
<rect x="289.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="304.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">298</text>
<rect x="241.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="256.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">43</text>
<rect x="193.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="208.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">329</text>
<rect x="145.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="160.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">271</text>
<rect x="97.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="112.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">126</text>
<rect x="49.0" y="246.0" width="30" height="16" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
<text x="64.0" y="258.0" class="val" text-anchor="middle" style="fill:#1D4ED8">301</text>
<text x="614.0" y="128.0" class="tw" text-anchor="start" style="fill:#EA580C">×85</text>
<text x="566.0" y="128.0" class="tw" text-anchor="start" style="fill:#EA580C">×148</text>
<text x="518.0" y="128.0" class="tw" text-anchor="start" style="fill:#EA580C">×111</text>
<rect x="835.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="850.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">8</text>
<rect x="787.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="802.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">7</text>
<rect x="739.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="754.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">6</text>
<rect x="691.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="706.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">5</text>
<rect x="643.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="658.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">8</text>
<rect x="595.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="610.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">258</text>
<rect x="547.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="562.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">214</text>
<rect x="499.0" y="138.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="514.0" y="150.0" class="val" text-anchor="middle" style="fill:#6D28D9">218</text>
<text x="710.0" y="182.0" class="tw" text-anchor="start" style="fill:#DB2777">×148</text>
<text x="518.0" y="182.0" class="tw" text-anchor="start" style="fill:#EA580C">×148</text>
<rect x="835.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="850.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">14</text>
<rect x="787.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="802.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">12</text>
<rect x="739.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="754.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">2</text>
<rect x="691.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="706.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">296</text>
<rect x="643.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="658.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">222</text>
<rect x="595.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="610.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">139</text>
<rect x="547.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="562.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">131</text>
<rect x="499.0" y="192.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="514.0" y="204.0" class="val" text-anchor="middle" style="fill:#6D28D9">191</text>
<rect x="835.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="850.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">26</text>
<rect x="787.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="802.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">2</text>
<rect x="739.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="754.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">298</text>
<rect x="691.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="706.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">43</text>
<rect x="643.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="658.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">24</text>
<rect x="595.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="610.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">83</text>
<rect x="547.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="562.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">322</text>
<rect x="499.0" y="246.0" width="30" height="16" rx="4" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
<text x="514.0" y="258.0" class="val" text-anchor="middle" style="fill:#6D28D9">277</text>
<rect x="48.0" y="62.0" width="32.8" height="17" rx="4" fill="#FFFFFF"/>
<text x="64.4" y="75.5" class="boxlab" text-anchor="middle" style="fill:#1D4ED8">FFT</text>
<rect x="498.0" y="62.0" width="32.8" height="17" rx="4" fill="#FFFFFF"/>
<text x="514.4" y="75.5" class="boxlab" text-anchor="middle" style="fill:#6D28D9">FFT</text>
<circle cx="625.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="625.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<circle cx="577.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="577.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<circle cx="529.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="529.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<circle cx="481.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="481.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<circle cx="433.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="433.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<circle cx="385.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="385.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<circle cx="337.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="337.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<circle cx="289.0" cy="316" r="9.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
<text x="289.0" y="320.5" class="op" text-anchor="middle" style="fill:#B45309">×</text>
<rect x="610.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="625.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">260</text>
<rect x="562.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="577.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">4</text>
<rect x="514.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="529.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">173</text>
<rect x="466.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="481.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">164</text>
<rect x="418.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="433.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">145</text>
<rect x="370.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="385.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">251</text>
<rect x="322.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="337.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">132</text>
<rect x="274.0" y="354.0" width="30" height="16" rx="4" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1"/>
<text x="289.0" y="366.0" class="val" text-anchor="middle" style="fill:#B45309">138</text>
<rect x="610.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="625.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">264</text>
<rect x="562.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="577.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">256</text>
<rect x="514.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="529.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">0</text>
<rect x="466.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="481.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">9</text>
<rect x="418.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="433.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">59</text>
<rect x="370.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="385.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">231</text>
<rect x="322.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="337.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">270</text>
<rect x="274.0" y="408.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="289.0" y="420.0" class="val" text-anchor="middle" style="fill:#0F766E">331</text>
<text x="485.0" y="438.0" class="tw" text-anchor="start" style="fill:#EA580C">×189</text>
<text x="293.0" y="438.0" class="tw" text-anchor="start" style="fill:#EA580C">×189</text>
<rect x="610.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="625.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">264</text>
<rect x="562.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="577.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">272</text>
<rect x="514.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="529.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">264</text>
<rect x="466.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="481.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">240</text>
<rect x="418.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="433.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">329</text>
<rect x="370.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="385.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">108</text>
<rect x="322.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="337.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">126</text>
<rect x="274.0" y="462.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="289.0" y="474.0" class="val" text-anchor="middle" style="fill:#0F766E">17</text>
<text x="389.0" y="492.0" class="tw" text-anchor="start" style="fill:#EA580C">×226</text>
<text x="341.0" y="492.0" class="tw" text-anchor="start" style="fill:#EA580C">×189</text>
<text x="293.0" y="492.0" class="tw" text-anchor="start" style="fill:#EA580C">×252</text>
<rect x="610.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="625.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">256</text>
<rect x="562.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="577.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">79</text>
<rect x="514.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="529.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">151</text>
<rect x="466.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="481.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">143</text>
<rect x="418.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="433.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">272</text>
<rect x="370.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="385.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">128</text>
<rect x="322.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="337.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">40</text>
<rect x="274.0" y="516.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="289.0" y="528.0" class="val" text-anchor="middle" style="fill:#0F766E">0</text>
<rect x="608.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="625.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="610.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="625.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">32</text>
<rect x="560.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="577.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="562.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="577.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">52</text>
<rect x="512.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="529.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="514.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="529.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">61</text>
<rect x="464.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="481.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="466.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="481.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">60</text>
<rect x="416.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="433.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="418.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="433.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">34</text>
<rect x="368.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="385.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="370.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="385.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">16</text>
<rect x="320.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="337.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="322.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="337.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">5</text>
<rect x="272.0" y="537.0" width="34" height="14" rx="7" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="289.0" y="547.6" class="tw" text-anchor="middle" style="fill:#EA580C">×295</text>
<rect x="274.0" y="556.0" width="30" height="16" rx="4" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
<text x="289.0" y="568.0" class="val" text-anchor="middle" style="fill:#0F766E">0</text>
<rect x="273.0" y="332.0" width="93.6" height="17" rx="4" fill="#FFFFFF"/>
<text x="319.8" y="345.5" class="boxlab" text-anchor="middle" style="fill:#0F766E">inverse FFT</text>
<rect x="610.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="625.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">32</text>
<rect x="609.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="625.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">2</text>
<rect x="562.0" y="598.0" width="30" height="16" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.2"/>
<text x="577.0" y="610.0" class="carry" text-anchor="middle" style="fill:#BE123C">+3</text>
<path d="M592.5 609.5 l6.5 1.2 l-3.4 4.6 Z" fill="#E11D48"/>
<rect x="562.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="577.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">55</text>
<rect x="561.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="577.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">5</text>
<rect x="514.0" y="598.0" width="30" height="16" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.2"/>
<text x="529.0" y="610.0" class="carry" text-anchor="middle" style="fill:#BE123C">+5</text>
<path d="M544.5 609.5 l6.5 1.2 l-3.4 4.6 Z" fill="#E11D48"/>
<rect x="514.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="529.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">66</text>
<rect x="513.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="529.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">6</text>
<rect x="466.0" y="598.0" width="30" height="16" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.2"/>
<text x="481.0" y="610.0" class="carry" text-anchor="middle" style="fill:#BE123C">+6</text>
<path d="M496.5 609.5 l6.5 1.2 l-3.4 4.6 Z" fill="#E11D48"/>
<rect x="466.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="481.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">66</text>
<rect x="465.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="481.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">6</text>
<rect x="418.0" y="598.0" width="30" height="16" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.2"/>
<text x="433.0" y="610.0" class="carry" text-anchor="middle" style="fill:#BE123C">+6</text>
<path d="M448.5 609.5 l6.5 1.2 l-3.4 4.6 Z" fill="#E11D48"/>
<rect x="418.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="433.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">40</text>
<rect x="417.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="433.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">0</text>
<rect x="370.0" y="598.0" width="30" height="16" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.2"/>
<text x="385.0" y="610.0" class="carry" text-anchor="middle" style="fill:#BE123C">+4</text>
<path d="M400.5 609.5 l6.5 1.2 l-3.4 4.6 Z" fill="#E11D48"/>
<rect x="370.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="385.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">20</text>
<rect x="369.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="385.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">0</text>
<rect x="322.0" y="598.0" width="30" height="16" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.2"/>
<text x="337.0" y="610.0" class="carry" text-anchor="middle" style="fill:#BE123C">+2</text>
<path d="M352.5 609.5 l6.5 1.2 l-3.4 4.6 Z" fill="#E11D48"/>
<rect x="322.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="337.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">7</text>
<rect x="321.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="337.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">7</text>
<rect x="274.0" y="598.0" width="30" height="16" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.2"/>
<text x="289.0" y="610.0" class="carry" text-anchor="middle" style="fill:#BE123C">+0</text>
<path d="M304.5 609.5 l6.5 1.2 l-3.4 4.6 Z" fill="#E11D48"/>
<rect x="274.0" y="626.0" width="30" height="16" rx="4" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
<text x="289.0" y="638.0" class="val" text-anchor="middle" style="fill:#BE123C">0</text>
<rect x="273.0" y="660.0" width="32" height="16" rx="4" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
<text x="289.0" y="672.0" class="valbold" text-anchor="middle" style="fill:#15803D">0</text>
<text x="430.0" y="720.0" class="big" text-anchor="middle" style="fill:#15803D">7</text>
<text x="447.0" y="720.0" class="big" text-anchor="middle" style="fill:#15803D">0</text>
<text x="464.0" y="720.0" class="big" text-anchor="middle" style="fill:#15803D">0</text>
<text x="481.0" y="720.0" class="big" text-anchor="middle" style="fill:#15803D">6</text>
<text x="498.0" y="720.0" class="big" text-anchor="middle" style="fill:#15803D">6</text>
<text x="515.0" y="720.0" class="big" text-anchor="middle" style="fill:#15803D">5</text>
<text x="532.0" y="720.0" class="big" text-anchor="middle" style="fill:#15803D">2</text>
<path d="M951.0 164.0 H946.0 V184.0 H951.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="965.0" y="178.0" class="eq" text-anchor="middle" style="fill:#6D28D9">5</text>
<text x="985.0" y="178.0" class="eq" text-anchor="middle" style="fill:#6D28D9">7</text>
<path d="M999.0 164.0 H1004.0 V184.0 H999.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="1015.0" y="178.0" class="eq" text-anchor="middle">·</text>
<path d="M1031.0 147.0 H1026.0 V199.0 H1031.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="1050.0" y="168.0" class="eq" text-anchor="middle" style="fill:#DB2777">−148</text>
<text x="1098.0" y="168.0" class="eq" text-anchor="middle" style="fill:#2C2C2A">1</text>
<text x="1050.0" y="192.0" class="eq" text-anchor="middle" style="fill:#DB2777">148</text>
<text x="1098.0" y="192.0" class="eq" text-anchor="middle" style="fill:#2C2C2A">1</text>
<path d="M1113.0 147.0 H1118.0 V199.0 H1113.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="1132.0" y="178.0" class="eq" text-anchor="middle">=</text>
<path d="M1149.0 164.0 H1144.0 V184.0 H1149.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="1163.0" y="178.0" class="eq" text-anchor="middle" style="fill:#6D28D9">296</text>
<text x="1201.0" y="178.0" class="eq" text-anchor="middle" style="fill:#6D28D9">12</text>
<path d="M1215.0 164.0 H1220.0 V184.0 H1215.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
</svg>
</figure>

The core ingredient is the [Fast Fourier Transform (FFT)](https://vitalik.eth.limo/general/2019/05/12/fft.html) (note: sometimes you will see people saying “number-theoretic transform” (NTT) instead). The algorithm:

* Split two integers into a base <span data-type="inlineMath" data-latex="b" data-display="no" data-evaluate="no">$b$</span>, each with <span data-type="inlineMath" data-latex="w" data-display="no" data-evaluate="no">$w$</span> digits
* Choose a modulus <span data-type="inlineMath" data-latex="m" data-display="no" data-evaluate="no">$m$</span> such that <span data-type="inlineMath" data-latex="w*(b-1)² &lt; m" data-display="no" data-evaluate="no">$w*(b-1)² \lt  m$</span>
* FFT the values. This reversibly converts the digits into a form in which multiplication can be done point-by-point, with no cross-terms
* Multiply point-by-point
* Inverse-FFT the values back
* Read the new digits off, applying carries

The algorithm is <span data-type="inlineMath" data-latex="O(n * log(n)^{1+\epsilon})" data-display="no" data-evaluate="no">$O(n * log(n)^{1+\epsilon})$</span> because:

* Each FFT has width <span data-type="inlineMath" data-latex="\frac{n}{log(n)}" data-display="no" data-evaluate="no">$\frac{n}{log(n)}$</span> values (modulus is <span data-type="inlineMath" data-latex="\approx log(n)" data-display="no" data-evaluate="no">$\approx log(n)$</span> bits to avoid overflows)-
* Depth <span data-type="inlineMath" data-latex="\approx log(n)" data-display="no" data-evaluate="no">$\approx log(n)$</span>
* The multiplications over the modulus are themselves <span data-type="inlineMath" data-latex="O(log(n)^{1+\epsilon})" data-display="no" data-evaluate="no">$O(log(n)^{1+\epsilon})$</span>
* Hence, the total work is <span data-type="inlineMath" data-latex="\frac{n}{log(n)} * log(n) * log(n)^{1 + \epsilon} = O(n * log(n)^{1+\epsilon})" data-display="no" data-evaluate="no">$\frac{n}{log(n)} * log(n) * log(n)^{1 + \epsilon} = O(n * log(n)^{1+\epsilon})$</span>

## Implementing an FFT with Walshes

In our improved algorithm, we will keep the above fundamental structure, except we will implement the FFT (and inverse FFT, which as you can see above is basically the same thing with a tiny tweak) in a different and asymptotically more efficient way.

Here, instead of working over a power-of-two width, we will work over a width that is a product of distinct primes. As it turns out, if you reorder <span data-type="inlineMath" data-latex="p_1 * p_2 * … * p_k" data-display="no" data-evaluate="no">$p_1 * p_2 * … * p_k$</span> values into a k-dimensional hyper-rectangle, where index <span data-type="inlineMath" data-latex="x" data-display="no" data-evaluate="no">$x$</span> in the full list gets put into position <span data-type="inlineMath" data-latex="(x\ mod\ p_1, x\ mod\ p_2\ …\ x\ mod\ p_k)" data-display="no" data-evaluate="no">$(x\ mod\ p_1, x\ mod\ p_2\ …\ x\ mod\ p_k)$</span>, then you do a size <span data-type="inlineMath" data-latex="p_i" data-display="no" data-evaluate="no">$p_i$</span> FFT along each axis, and then you shift back, you get a valid FFT of the whole thing. Here’s what this looks like for 3 × 5:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1237 310" width="1237" height="310" class="svg-scope-1bywzcu">
<title>A 15-point FFT as a 3 by 5 grid</title>
<desc>Fifteen values 1 to 15 are placed in a 3 by 5 grid at (v mod 3, v mod 5). Each row gets a 3-point FFT, then each column a 5-point FFT, mod 241. Reading the grid back by the same rule gives the 15-point FFT.</desc>
<style>.svg-scope-1bywzcu text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-1bywzcu .val { font-size: 12.5px; font-weight: 600 }
.svg-scope-1bywzcu .lab { font-size: 14px; font-weight: 700 }</style>
<rect width="1237" height="310" fill="#FFFFFF"/>
<line x1="47.0" y1="37.0" x2="237.4" y2="114.7" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="243.0,117.0 236.4,117.2 238.5,112.2" fill="#93C5FD" opacity="0.75"/>
<line x1="87.0" y1="37.0" x2="279.8" y2="144.1" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="285.0,147.0 278.4,146.4 281.1,141.7" fill="#93C5FD" opacity="0.75"/>
<line x1="127.0" y1="37.0" x2="322.1" y2="173.6" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="327.0,177.0 320.5,175.8 323.6,171.3" fill="#93C5FD" opacity="0.75"/>
<line x1="167.0" y1="37.0" x2="363.4" y2="114.8" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="369.0,117.0 362.4,117.3 364.4,112.3" fill="#93C5FD" opacity="0.75"/>
<line x1="207.0" y1="37.0" x2="405.7" y2="144.2" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="411.0,147.0 404.4,146.5 407.0,141.8" fill="#93C5FD" opacity="0.75"/>
<line x1="247.0" y1="37.0" x2="243.2" y2="171.0" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="243.0,177.0 240.5,170.9 245.9,171.1" fill="#93C5FD" opacity="0.75"/>
<line x1="287.0" y1="37.0" x2="285.1" y2="111.0" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="285.0,117.0 282.5,110.9 287.8,111.1" fill="#93C5FD" opacity="0.75"/>
<line x1="327.0" y1="37.0" x2="327.0" y2="141.0" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="327.0,147.0 324.3,141.0 329.7,141.0" fill="#93C5FD" opacity="0.75"/>
<line x1="367.0" y1="37.0" x2="368.9" y2="171.0" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="369.0,177.0 366.2,171.0 371.6,171.0" fill="#93C5FD" opacity="0.75"/>
<line x1="407.0" y1="37.0" x2="410.7" y2="111.0" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="411.0,117.0 408.0,111.1 413.4,110.9" fill="#93C5FD" opacity="0.75"/>
<line x1="447.0" y1="37.0" x2="248.3" y2="144.2" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="243.0,147.0 247.0,141.8 249.6,146.5" fill="#93C5FD" opacity="0.75"/>
<line x1="487.0" y1="37.0" x2="289.9" y2="173.6" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="285.0,177.0 288.4,171.4 291.5,175.8" fill="#93C5FD" opacity="0.75"/>
<line x1="527.0" y1="37.0" x2="332.6" y2="114.8" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="327.0,117.0 331.6,112.3 333.6,117.3" fill="#93C5FD" opacity="0.75"/>
<line x1="567.0" y1="37.0" x2="374.2" y2="144.1" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="369.0,147.0 372.9,141.7 375.6,146.4" fill="#93C5FD" opacity="0.75"/>
<line x1="607.0" y1="37.0" x2="415.9" y2="173.5" stroke="#93C5FD" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="411.0,177.0 414.3,171.3 417.5,175.7" fill="#93C5FD" opacity="0.75"/>
<line x1="839.0" y1="139.0" x2="647.9" y2="271.6" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="643.0,275.0 646.4,269.4 649.5,273.8" fill="#5EEAD4" opacity="0.75"/>
<line x1="881.0" y1="169.0" x2="688.3" y2="272.2" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="683.0,275.0 687.0,269.8 689.6,274.5" fill="#5EEAD4" opacity="0.75"/>
<line x1="923.0" y1="199.0" x2="728.6" y2="272.9" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="723.0,275.0 727.6,270.3 729.6,275.4" fill="#5EEAD4" opacity="0.75"/>
<line x1="965.0" y1="139.0" x2="768.0" y2="271.6" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="763.0,275.0 766.5,269.4 769.5,273.9" fill="#5EEAD4" opacity="0.75"/>
<line x1="1007.0" y1="169.0" x2="808.3" y2="272.2" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="803.0,275.0 807.1,269.8 809.6,274.6" fill="#5EEAD4" opacity="0.75"/>
<line x1="839.0" y1="199.0" x2="842.7" y2="269.0" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="843.0,275.0 840.0,269.2 845.4,268.9" fill="#5EEAD4" opacity="0.75"/>
<line x1="881.0" y1="139.0" x2="882.9" y2="269.0" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="883.0,275.0 880.2,269.0 885.6,269.0" fill="#5EEAD4" opacity="0.75"/>
<line x1="923.0" y1="169.0" x2="923.0" y2="269.0" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="923.0,275.0 920.3,269.0 925.7,269.0" fill="#5EEAD4" opacity="0.75"/>
<line x1="965.0" y1="199.0" x2="963.2" y2="269.0" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="963.0,275.0 960.5,268.9 965.9,269.1" fill="#5EEAD4" opacity="0.75"/>
<line x1="1007.0" y1="139.0" x2="1003.2" y2="269.0" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="1003.0,275.0 1000.5,268.9 1005.9,269.1" fill="#5EEAD4" opacity="0.75"/>
<line x1="839.0" y1="169.0" x2="1037.7" y2="272.2" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="1043.0,275.0 1036.4,274.6 1038.9,269.8" fill="#5EEAD4" opacity="0.75"/>
<line x1="881.0" y1="199.0" x2="1077.4" y2="272.9" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="1083.0,275.0 1076.4,275.4 1078.3,270.4" fill="#5EEAD4" opacity="0.75"/>
<line x1="923.0" y1="139.0" x2="1118.0" y2="271.6" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="1123.0,275.0 1116.5,273.9 1119.6,269.4" fill="#5EEAD4" opacity="0.75"/>
<line x1="965.0" y1="169.0" x2="1157.7" y2="272.2" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="1163.0,275.0 1156.4,274.5 1159.0,269.8" fill="#5EEAD4" opacity="0.75"/>
<line x1="1007.0" y1="199.0" x2="1197.4" y2="272.8" stroke="#5EEAD4" stroke-width="1.2" opacity="0.75" stroke-linecap="round"/>
<polygon points="1203.0,275.0 1196.4,275.3 1198.4,270.3" fill="#5EEAD4" opacity="0.75"/>
<rect x="223.0" y="113.0" width="40.0" height="90.0" rx="12.0" fill="none" stroke="#3B82F6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="265.0" y="113.0" width="40.0" height="90.0" rx="12.0" fill="none" stroke="#3B82F6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="307.0" y="113.0" width="40.0" height="90.0" rx="12.0" fill="none" stroke="#3B82F6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="349.0" y="113.0" width="40.0" height="90.0" rx="12.0" fill="none" stroke="#3B82F6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="391.0" y="113.0" width="40.0" height="90.0" rx="12.0" fill="none" stroke="#3B82F6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="519.0" y="114.0" width="212.0" height="28.0" rx="12.0" fill="none" stroke="#8B5CF6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="519.0" y="144.0" width="212.0" height="28.0" rx="12.0" fill="none" stroke="#8B5CF6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="519.0" y="174.0" width="212.0" height="28.0" rx="12.0" fill="none" stroke="#8B5CF6" stroke-width="1.7" stroke-dasharray="0.1 5" stroke-linecap="round"/>
<rect x="30.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="47.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="70.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="87.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">2</text>
<rect x="110.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="127.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">3</text>
<rect x="150.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="167.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="190.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="207.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">5</text>
<rect x="230.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="247.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">6</text>
<rect x="270.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="287.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">7</text>
<rect x="310.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="327.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">8</text>
<rect x="350.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="367.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">9</text>
<rect x="390.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="407.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">10</text>
<rect x="430.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="447.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">11</text>
<rect x="470.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="487.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">12</text>
<rect x="510.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="527.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">13</text>
<rect x="550.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="567.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">14</text>
<rect x="590.0" y="15.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="607.0" y="30.5" class="val" text-anchor="middle" style="fill:#1D4ED8">15</text>
<rect x="226.0" y="117.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="243.0" y="132.5" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="268.0" y="147.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="285.0" y="162.5" class="val" text-anchor="middle" style="fill:#1D4ED8">2</text>
<rect x="310.0" y="177.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="327.0" y="192.5" class="val" text-anchor="middle" style="fill:#1D4ED8">3</text>
<rect x="352.0" y="117.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="369.0" y="132.5" class="val" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="394.0" y="147.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="411.0" y="162.5" class="val" text-anchor="middle" style="fill:#1D4ED8">5</text>
<rect x="226.0" y="177.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="243.0" y="192.5" class="val" text-anchor="middle" style="fill:#1D4ED8">6</text>
<rect x="268.0" y="117.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="285.0" y="132.5" class="val" text-anchor="middle" style="fill:#1D4ED8">7</text>
<rect x="310.0" y="147.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="327.0" y="162.5" class="val" text-anchor="middle" style="fill:#1D4ED8">8</text>
<rect x="352.0" y="177.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="369.0" y="192.5" class="val" text-anchor="middle" style="fill:#1D4ED8">9</text>
<rect x="394.0" y="117.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="411.0" y="132.5" class="val" text-anchor="middle" style="fill:#1D4ED8">10</text>
<rect x="226.0" y="147.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="243.0" y="162.5" class="val" text-anchor="middle" style="fill:#1D4ED8">11</text>
<rect x="268.0" y="177.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="285.0" y="192.5" class="val" text-anchor="middle" style="fill:#1D4ED8">12</text>
<rect x="310.0" y="117.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="327.0" y="132.5" class="val" text-anchor="middle" style="fill:#1D4ED8">13</text>
<rect x="352.0" y="147.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="369.0" y="162.5" class="val" text-anchor="middle" style="fill:#1D4ED8">14</text>
<rect x="394.0" y="177.0" width="34" height="22" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="411.0" y="192.5" class="val" text-anchor="middle" style="fill:#1D4ED8">15</text>
<line x1="449" y1="158" x2="494" y2="158" stroke="#3B82F6" stroke-width="2.4" stroke-linecap="round"/>
<polygon points="503,158 492,152 492,164" fill="#3B82F6"/>
<text x="476.0" y="146.0" class="lab" text-anchor="middle" style="fill:#1D4ED8">FFT</text>
<rect x="524.0" y="117.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="541.0" y="132.5" class="val" text-anchor="middle" style="fill:#6D28D9">18</text>
<rect x="566.0" y="117.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="583.0" y="132.5" class="val" text-anchor="middle" style="fill:#6D28D9">21</text>
<rect x="608.0" y="117.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="625.0" y="132.5" class="val" text-anchor="middle" style="fill:#6D28D9">24</text>
<rect x="650.0" y="117.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="667.0" y="132.5" class="val" text-anchor="middle" style="fill:#6D28D9">27</text>
<rect x="692.0" y="117.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="709.0" y="132.5" class="val" text-anchor="middle" style="fill:#6D28D9">30</text>
<rect x="524.0" y="147.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="541.0" y="162.5" class="val" text-anchor="middle" style="fill:#6D28D9">70</text>
<rect x="566.0" y="147.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="583.0" y="162.5" class="val" text-anchor="middle" style="fill:#6D28D9">86</text>
<rect x="608.0" y="147.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="625.0" y="162.5" class="val" text-anchor="middle" style="fill:#6D28D9">85</text>
<rect x="650.0" y="147.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="667.0" y="162.5" class="val" text-anchor="middle" style="fill:#6D28D9">70</text>
<rect x="692.0" y="147.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="709.0" y="162.5" class="val" text-anchor="middle" style="fill:#6D28D9">86</text>
<rect x="524.0" y="177.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="541.0" y="192.5" class="val" text-anchor="middle" style="fill:#6D28D9">156</text>
<rect x="566.0" y="177.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="583.0" y="192.5" class="val" text-anchor="middle" style="fill:#6D28D9">155</text>
<rect x="608.0" y="177.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="625.0" y="192.5" class="val" text-anchor="middle" style="fill:#6D28D9">171</text>
<rect x="650.0" y="177.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="667.0" y="192.5" class="val" text-anchor="middle" style="fill:#6D28D9">156</text>
<rect x="692.0" y="177.0" width="34" height="22" rx="5" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.1"/>
<text x="709.0" y="192.5" class="val" text-anchor="middle" style="fill:#6D28D9">155</text>
<line x1="747" y1="158" x2="792" y2="158" stroke="#8B5CF6" stroke-width="2.4" stroke-linecap="round"/>
<polygon points="801,158 790,152 790,164" fill="#8B5CF6"/>
<text x="774.0" y="146.0" class="lab" text-anchor="middle" style="fill:#6D28D9">FFT</text>
<rect x="822.0" y="117.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="839.0" y="132.5" class="val" text-anchor="middle" style="fill:#0F766E">120</text>
<rect x="864.0" y="117.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="881.0" y="132.5" class="val" text-anchor="middle" style="fill:#0F766E">201</text>
<rect x="906.0" y="117.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="923.0" y="132.5" class="val" text-anchor="middle" style="fill:#0F766E">31</text>
<rect x="948.0" y="117.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="965.0" y="132.5" class="val" text-anchor="middle" style="fill:#0F766E">195</text>
<rect x="990.0" y="117.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1007.0" y="132.5" class="val" text-anchor="middle" style="fill:#0F766E">25</text>
<rect x="822.0" y="147.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="839.0" y="162.5" class="val" text-anchor="middle" style="fill:#0F766E">156</text>
<rect x="864.0" y="147.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="881.0" y="162.5" class="val" text-anchor="middle" style="fill:#0F766E">232</text>
<rect x="906.0" y="147.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="923.0" y="162.5" class="val" text-anchor="middle" style="fill:#0F766E">117</text>
<rect x="948.0" y="147.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="965.0" y="162.5" class="val" text-anchor="middle" style="fill:#0F766E">12</text>
<rect x="990.0" y="147.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1007.0" y="162.5" class="val" text-anchor="middle" style="fill:#0F766E">74</text>
<rect x="822.0" y="177.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="839.0" y="192.5" class="val" text-anchor="middle" style="fill:#0F766E">70</text>
<rect x="864.0" y="177.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="881.0" y="192.5" class="val" text-anchor="middle" style="fill:#0F766E">152</text>
<rect x="906.0" y="177.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="923.0" y="192.5" class="val" text-anchor="middle" style="fill:#0F766E">214</text>
<rect x="948.0" y="177.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="965.0" y="192.5" class="val" text-anchor="middle" style="fill:#0F766E">109</text>
<rect x="990.0" y="177.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1007.0" y="192.5" class="val" text-anchor="middle" style="fill:#0F766E">235</text>
<rect x="626.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="643.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">120</text>
<rect x="666.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="683.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">232</text>
<rect x="706.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="723.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">214</text>
<rect x="746.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="763.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">195</text>
<rect x="786.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="803.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">74</text>
<rect x="826.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="843.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">70</text>
<rect x="866.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="883.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">201</text>
<rect x="906.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="923.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">117</text>
<rect x="946.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="963.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">109</text>
<rect x="986.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1003.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">25</text>
<rect x="1026.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1043.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">156</text>
<rect x="1066.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1083.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">152</text>
<rect x="1106.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1123.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">31</text>
<rect x="1146.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1163.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">12</text>
<rect x="1186.0" y="275.0" width="34" height="22" rx="5" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.1"/>
<text x="1203.0" y="290.5" class="val" text-anchor="middle" style="fill:#0F766E">235</text>
</svg>
</figure>

For this kind of decomposition, you can only use each prime once. Hence, as the width goes up, the primes you use will get bigger and bigger - scaling roughly with <span data-type="inlineMath" data-latex="log(w)" data-display="no" data-evaluate="no">$log(w)$</span>. Fortunately, we have efficient - less *concretely* efficient but still asymptotically <span data-type="inlineMath" data-latex="O(n * log(n)^{1+\epsilon})" data-display="no" data-evaluate="no">$O(n * log(n)^{1+\epsilon})$</span> - ways to do these FFTs. One of these is [Rader’s algorithm](https://en.wikipedia.org/wiki/Rader's_FFT_algorithm). Here’s what a size-3 Rader looks like internally:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 686 442" width="686" height="442" class="svg-scope-1oufx0e">
<title>A size-3 FFT from butterflies, one expanded into sqrt(NOT)</title>
<desc>Three wires 1, 11, 6; butterflies and diagonal multipliers mod 241 give 18, 70, 156. The first butterfly is written as (i - 1) diag(-i, 1) C diag(-i, 1) with C = sqrt(NOT), symbolically and in numbers.</desc>
<style>.svg-scope-1oufx0e text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-1oufx0e .val { font-size: 12.5px; font-weight: 600 }
.svg-scope-1oufx0e .mul { font-size: 10.5px; font-weight: 700 }
.svg-scope-1oufx0e .lab { font-size: 13px; font-weight: 700 }
.svg-scope-1oufx0e .eq { font-size: 15px; font-weight: 600 }</style>
<rect width="686" height="442" fill="#FFFFFF"/>
<rect x="26" y="12" width="216" height="424" rx="10" fill="#EFF6FF" fill-opacity="0.45" stroke="#3B82F6" stroke-width="1.8" stroke-dasharray="0.1 5.5" stroke-linecap="round"/>
<line x1="60.0" y1="43.0" x2="60.0" y2="61.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="43.0" x2="134.0" y2="61.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="43.0" x2="208.0" y2="61.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="79.0" x2="60.0" y2="111.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="129.0" x2="60.0" y2="147.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="129.0" x2="134.0" y2="147.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="129.0" x2="208.0" y2="147.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="166.0" x2="60.0" y2="196.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="166.0" x2="134.0" y2="196.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="166.0" x2="134.0" y2="196.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="166.0" x2="60.0" y2="196.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="165.0" x2="208.0" y2="197.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="215.0" x2="60.0" y2="233.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="215.0" x2="134.0" y2="233.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="215.0" x2="208.0" y2="233.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="252.0" x2="60.0" y2="282.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="252.0" x2="134.0" y2="282.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="252.0" x2="134.0" y2="282.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="252.0" x2="60.0" y2="282.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="251.0" x2="208.0" y2="283.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="301.0" x2="60.0" y2="319.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="301.0" x2="134.0" y2="319.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="301.0" x2="208.0" y2="319.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="338.0" x2="134.0" y2="368.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="338.0" x2="208.0" y2="368.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="338.0" x2="208.0" y2="368.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="338.0" x2="134.0" y2="368.0" stroke="#3B82F6" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="337.0" x2="60.0" y2="369.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="60.0" y1="387.0" x2="60.0" y2="405.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="134.0" y1="387.0" x2="134.0" y2="405.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<line x1="208.0" y1="387.0" x2="208.0" y2="405.0" stroke="#BFDBFE" stroke-width="1.4" stroke-linecap="round"/>
<rect x="330" y="18" width="340" height="150" rx="10" fill="#FDF2F8" stroke="#DB2777" stroke-width="1.4"/>
<line x1="134.0" y1="80.0" x2="134.0" y2="110.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round"/>
<line x1="208.0" y1="80.0" x2="208.0" y2="110.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round"/>
<line x1="134.0" y1="80.0" x2="208.0" y2="110.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round"/>
<line x1="208.0" y1="80.0" x2="134.0" y2="110.0" stroke="#DB2777" stroke-width="2.6" stroke-linecap="round"/>
<circle cx="171.0" cy="95.0" r="11" fill="none" stroke="#DB2777" stroke-width="1.5"/>
<line x1="182.0" y1="95.0" x2="330.0" y2="60.0" stroke="#DB2777" stroke-width="1.4" stroke-linecap="round"/>
<rect x="115.0" y="44.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="134.0" y="56.0" class="mul" text-anchor="middle" style="fill:#EA580C">×64</text>
<rect x="41.0" y="130.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="60.0" y="142.0" class="mul" text-anchor="middle" style="fill:#EA580C">×64</text>
<rect x="115.0" y="130.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="134.0" y="142.0" class="mul" text-anchor="middle" style="fill:#EA580C">×8</text>
<rect x="189.0" y="130.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="208.0" y="142.0" class="mul" text-anchor="middle" style="fill:#EA580C">×77</text>
<rect x="41.0" y="216.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="60.0" y="228.0" class="mul" text-anchor="middle" style="fill:#EA580C">×123</text>
<rect x="115.0" y="216.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="134.0" y="228.0" class="mul" text-anchor="middle" style="fill:#EA580C">×58</text>
<rect x="41.0" y="302.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="60.0" y="314.0" class="mul" text-anchor="middle" style="fill:#EA580C">×178</text>
<rect x="115.0" y="302.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="134.0" y="314.0" class="mul" text-anchor="middle" style="fill:#EA580C">×8</text>
<rect x="115.0" y="388.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="134.0" y="400.0" class="mul" text-anchor="middle" style="fill:#EA580C">×178</text>
<rect x="189.0" y="388.5" width="38" height="15" rx="7.5" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>
<text x="208.0" y="400.0" class="mul" text-anchor="middle" style="fill:#EA580C">×176</text>
<rect x="43.0" y="25.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="38.3" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="117.0" y="25.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="38.3" class="val" text-anchor="middle" style="fill:#1D4ED8">11</text>
<rect x="191.0" y="25.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="38.3" class="val" text-anchor="middle" style="fill:#1D4ED8">6</text>
<rect x="43.0" y="61.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="74.3" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="117.0" y="61.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="74.3" class="val" text-anchor="middle" style="fill:#1D4ED8">222</text>
<rect x="191.0" y="61.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="74.3" class="val" text-anchor="middle" style="fill:#1D4ED8">6</text>
<rect x="43.0" y="111.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="124.3" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="117.0" y="111.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="124.3" class="val" text-anchor="middle" style="fill:#1D4ED8">191</text>
<rect x="191.0" y="111.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="124.3" class="val" text-anchor="middle" style="fill:#1D4ED8">37</text>
<rect x="43.0" y="147.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="160.3" class="val" text-anchor="middle" style="fill:#1D4ED8">64</text>
<rect x="117.0" y="147.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="160.3" class="val" text-anchor="middle" style="fill:#1D4ED8">82</text>
<rect x="191.0" y="147.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="160.3" class="val" text-anchor="middle" style="fill:#1D4ED8">198</text>
<rect x="43.0" y="197.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="210.3" class="val" text-anchor="middle" style="fill:#1D4ED8">167</text>
<rect x="117.0" y="197.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="210.3" class="val" text-anchor="middle" style="fill:#1D4ED8">220</text>
<rect x="191.0" y="197.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="210.3" class="val" text-anchor="middle" style="fill:#1D4ED8">198</text>
<rect x="43.0" y="233.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="246.3" class="val" text-anchor="middle" style="fill:#1D4ED8">56</text>
<rect x="117.0" y="233.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="246.3" class="val" text-anchor="middle" style="fill:#1D4ED8">228</text>
<rect x="191.0" y="233.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="246.3" class="val" text-anchor="middle" style="fill:#1D4ED8">198</text>
<rect x="43.0" y="283.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="296.3" class="val" text-anchor="middle" style="fill:#1D4ED8">103</text>
<rect x="117.0" y="283.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="296.3" class="val" text-anchor="middle" style="fill:#1D4ED8">181</text>
<rect x="191.0" y="283.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="296.3" class="val" text-anchor="middle" style="fill:#1D4ED8">198</text>
<rect x="43.0" y="319.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="332.3" class="val" text-anchor="middle" style="fill:#1D4ED8">18</text>
<rect x="117.0" y="319.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="332.3" class="val" text-anchor="middle" style="fill:#1D4ED8">2</text>
<rect x="191.0" y="319.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="332.3" class="val" text-anchor="middle" style="fill:#1D4ED8">198</text>
<rect x="43.0" y="369.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="382.3" class="val" text-anchor="middle" style="fill:#1D4ED8">18</text>
<rect x="117.0" y="369.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="382.3" class="val" text-anchor="middle" style="fill:#1D4ED8">106</text>
<rect x="191.0" y="369.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="382.3" class="val" text-anchor="middle" style="fill:#1D4ED8">94</text>
<rect x="43.0" y="405.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="60.0" y="418.3" class="val" text-anchor="middle" style="fill:#1D4ED8">18</text>
<rect x="117.0" y="405.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="134.0" y="418.3" class="val" text-anchor="middle" style="fill:#1D4ED8">70</text>
<rect x="191.0" y="405.0" width="34" height="18" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="208.0" y="418.3" class="val" text-anchor="middle" style="fill:#1D4ED8">156</text>
<rect x="38" y="3" width="38" height="17" rx="4" fill="#FFFFFF"/>
<text x="57.0" y="16.0" class="lab" text-anchor="middle" style="fill:#1D4ED8">FFT</text>
<path d="M353.0 51.0 H348.0 V71.0 H353.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="372.0" y="65.0" class="eq" text-anchor="middle" style="fill:#1D4ED8">222</text>
<text x="404.0" y="65.0" class="eq" text-anchor="middle" style="fill:#1D4ED8">6</text>
<path d="M423.0 51.0 H428.0 V71.0 H423.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="439.0" y="65.0" class="eq" text-anchor="middle" style="fill:#2C2C2A">·</text>
<path d="M455.0 39.0 H450.0 V83.0 H455.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="478.0" y="56.0" class="eq" text-anchor="middle" style="fill:#DB2777">89</text>
<text x="518.0" y="56.0" class="eq" text-anchor="middle" style="fill:#DB2777">153</text>
<text x="478.0" y="79.0" class="eq" text-anchor="middle" style="fill:#DB2777">153</text>
<text x="518.0" y="79.0" class="eq" text-anchor="middle" style="fill:#DB2777">89</text>
<path d="M541.0 39.0 H546.0 V83.0 H541.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="557.0" y="65.0" class="eq" text-anchor="middle" style="fill:#2C2C2A">=</text>
<path d="M573.0 51.0 H568.0 V71.0 H573.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="592.0" y="65.0" class="eq" text-anchor="middle" style="fill:#1D4ED8">191</text>
<text x="624.0" y="65.0" class="eq" text-anchor="middle" style="fill:#1D4ED8">37</text>
<path d="M643.0 51.0 H648.0 V71.0 H643.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<path d="M353.0 109.0 H348.0 V153.0 H353.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="376.0" y="126.0" class="eq" text-anchor="middle" style="fill:#DB2777">89</text>
<text x="416.0" y="126.0" class="eq" text-anchor="middle" style="fill:#DB2777">153</text>
<text x="376.0" y="149.0" class="eq" text-anchor="middle" style="fill:#DB2777">153</text>
<text x="416.0" y="149.0" class="eq" text-anchor="middle" style="fill:#DB2777">89</text>
<path d="M439.0 109.0 H444.0 V153.0 H439.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="455.0" y="135.0" class="eq" text-anchor="middle" style="fill:#2C2C2A">=</text>
<text x="472.0" y="135.0" class="eq" text-anchor="middle" style="fill:#DB2777">½</text>
<path d="M485.0 109.0 H480.0 V153.0 H485.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="508.0" y="126.0" class="eq" text-anchor="middle" style="fill:#DB2777">1+i</text>
<text x="548.0" y="126.0" class="eq" text-anchor="middle" style="fill:#DB2777">1−i</text>
<text x="508.0" y="149.0" class="eq" text-anchor="middle" style="fill:#DB2777">1−i</text>
<text x="548.0" y="149.0" class="eq" text-anchor="middle" style="fill:#DB2777">1+i</text>
<path d="M571.0 109.0 H576.0 V153.0 H571.0" fill="none" stroke="#2C2C2A" stroke-width="1.4"/>
<text x="590.0" y="135.0" class="eq" text-anchor="start" style="fill:#6B7280">i = 177</text>
</svg>
</figure>

The core ingredient in each of the Raders is the “<span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> gate”, the 2×2 matrix that we multiply the pair of values by in each “butterfly” step. This matrix is called <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> because if you apply it twice it sends <span data-type="inlineMath" data-latex="(a, b)" data-display="no" data-evaluate="no">$(a, b)$</span> to <span data-type="inlineMath" data-latex="(b, a)" data-display="no" data-evaluate="no">$(b, a)$</span>. Larger Raders are similarly a mix of <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> matrices and per-item multiplications at specific points.

Now, here is the core trick. Instead of doing the FFTs along each dimension (ie. each prime) one after the other, we do all of them in parallel. We structure it so that the butterflies are done *at the same time* wherever possible. Whenever there are butterflies happening along k dimensions simultaneously, we replace them with a k-dimensional Walsh transform.

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 832 342" width="832" height="342" class="svg-scope-11bx17f">
<title>One size-3 step and one size-5 step tensored</title>
<style>.svg-scope-11bx17f text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-11bx17f .val { font-size: 13px; font-weight: 600 }
.svg-scope-11bx17f .lab { font-size: 14px; font-weight: 700 }
.svg-scope-11bx17f .lab2 { font-size: 13px; font-weight: 700 }</style>
<rect width="832" height="342" fill="#FFFFFF"/>
<line x1="212.0" y1="209.0" x2="212.0" y2="283.0" stroke="#3B82F6" stroke-width="1.8"/>
<line x1="288.0" y1="209.0" x2="288.0" y2="283.0" stroke="#3B82F6" stroke-width="1.8"/>
<line x1="364.0" y1="209.0" x2="364.0" y2="283.0" stroke="#3B82F6" stroke-width="1.8"/>
<line x1="440.0" y1="209.0" x2="440.0" y2="283.0" stroke="#3B82F6" stroke-width="1.8"/>
<line x1="516.0" y1="209.0" x2="516.0" y2="283.0" stroke="#3B82F6" stroke-width="1.8"/>
<path d="M288.0 84.0 C294.0 58.0 434.0 58.0 440.0 84.0" fill="none" stroke="#8B5CF6" stroke-width="1.8"/>
<path d="M364.0 108.0 C370.0 134.0 510.0 134.0 516.0 108.0" fill="none" stroke="#8B5CF6" stroke-width="1.8"/>
<path d="M288.0 184.0 C294.0 158.0 434.0 158.0 440.0 184.0" fill="none" stroke="#8B5CF6" stroke-width="1.8"/>
<path d="M364.0 208.0 C370.0 234.0 510.0 234.0 516.0 208.0" fill="none" stroke="#8B5CF6" stroke-width="1.8"/>
<path d="M288.0 284.0 C294.0 258.0 434.0 258.0 440.0 284.0" fill="none" stroke="#8B5CF6" stroke-width="1.8"/>
<path d="M364.0 308.0 C370.0 334.0 510.0 334.0 516.0 308.0" fill="none" stroke="#8B5CF6" stroke-width="1.8"/>
<rect x="644" y="194.0" width="124" height="104.0" rx="10" fill="#FDF2F8" stroke="#DB2777" stroke-width="1.6"/>
<path d="M462 246.0 C590 246.0 610 246.0 636 246.0" fill="none" stroke="#DB2777" stroke-width="2"/>
<polygon points="212.0,283.0 214.9,276.5 209.1,276.5" fill="#3B82F6"/>
<polygon points="212.0,209.0 209.1,215.5 214.9,215.5" fill="#3B82F6"/>
<polygon points="288.0,283.0 290.9,276.5 285.1,276.5" fill="#3B82F6"/>
<polygon points="288.0,209.0 285.1,215.5 290.9,215.5" fill="#3B82F6"/>
<polygon points="364.0,283.0 366.9,276.5 361.1,276.5" fill="#3B82F6"/>
<polygon points="364.0,209.0 361.1,215.5 366.9,215.5" fill="#3B82F6"/>
<polygon points="440.0,283.0 442.9,276.5 437.1,276.5" fill="#3B82F6"/>
<polygon points="440.0,209.0 437.1,215.5 442.9,215.5" fill="#3B82F6"/>
<polygon points="516.0,283.0 518.9,276.5 513.1,276.5" fill="#3B82F6"/>
<polygon points="516.0,209.0 513.1,215.5 518.9,215.5" fill="#3B82F6"/>
<polygon points="288.0,84.0 292.4,78.4 286.8,77.0" fill="#8B5CF6"/>
<polygon points="440.0,84.0 441.2,77.0 435.6,78.4" fill="#8B5CF6"/>
<polygon points="364.0,108.0 362.8,115.0 368.4,113.6" fill="#8B5CF6"/>
<polygon points="516.0,108.0 511.6,113.6 517.2,115.0" fill="#8B5CF6"/>
<polygon points="288.0,184.0 292.4,178.4 286.8,177.0" fill="#8B5CF6"/>
<polygon points="440.0,184.0 441.2,177.0 435.6,178.4" fill="#8B5CF6"/>
<polygon points="364.0,208.0 362.8,215.0 368.4,213.6" fill="#8B5CF6"/>
<polygon points="516.0,208.0 511.6,213.6 517.2,215.0" fill="#8B5CF6"/>
<polygon points="288.0,284.0 292.4,278.4 286.8,277.0" fill="#8B5CF6"/>
<polygon points="440.0,284.0 441.2,277.0 435.6,278.4" fill="#8B5CF6"/>
<polygon points="364.0,308.0 362.8,315.0 368.4,313.6" fill="#8B5CF6"/>
<polygon points="516.0,308.0 511.6,313.6 517.2,315.0" fill="#8B5CF6"/>
<rect x="193" y="84" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="212.0" y="101.0" class="val" text-anchor="middle" style="fill:#1D4ED8">1</text>
<rect x="269" y="184" width="38" height="24" rx="5" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
<text x="288.0" y="201.0" class="val" text-anchor="middle" style="fill:#DB2777">2</text>
<rect x="345" y="284" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="364.0" y="301.0" class="val" text-anchor="middle" style="fill:#1D4ED8">3</text>
<rect x="421" y="84" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="440.0" y="101.0" class="val" text-anchor="middle" style="fill:#1D4ED8">4</text>
<rect x="497" y="184" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="516.0" y="201.0" class="val" text-anchor="middle" style="fill:#1D4ED8">5</text>
<rect x="193" y="284" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="212.0" y="301.0" class="val" text-anchor="middle" style="fill:#1D4ED8">6</text>
<rect x="269" y="84" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="288.0" y="101.0" class="val" text-anchor="middle" style="fill:#1D4ED8">7</text>
<rect x="345" y="184" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="364.0" y="201.0" class="val" text-anchor="middle" style="fill:#1D4ED8">8</text>
<rect x="421" y="284" width="38" height="24" rx="5" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
<text x="440.0" y="301.0" class="val" text-anchor="middle" style="fill:#DB2777">9</text>
<rect x="497" y="84" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="516.0" y="101.0" class="val" text-anchor="middle" style="fill:#1D4ED8">10</text>
<rect x="193" y="184" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="212.0" y="201.0" class="val" text-anchor="middle" style="fill:#1D4ED8">11</text>
<rect x="269" y="284" width="38" height="24" rx="5" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
<text x="288.0" y="301.0" class="val" text-anchor="middle" style="fill:#DB2777">12</text>
<rect x="345" y="84" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="364.0" y="101.0" class="val" text-anchor="middle" style="fill:#1D4ED8">13</text>
<rect x="421" y="184" width="38" height="24" rx="5" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
<text x="440.0" y="201.0" class="val" text-anchor="middle" style="fill:#DB2777">14</text>
<rect x="497" y="284" width="38" height="24" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
<text x="516.0" y="301.0" class="val" text-anchor="middle" style="fill:#1D4ED8">15</text>
<rect x="659" y="212.0" width="38" height="24" rx="5" fill="#FFFFFF" stroke="#DB2777" stroke-width="1.6"/>
<text x="678.0" y="229.0" class="val" text-anchor="middle" style="fill:#DB2777">2</text>
<rect x="715" y="212.0" width="38" height="24" rx="5" fill="#FFFFFF" stroke="#DB2777" stroke-width="1.6"/>
<text x="734.0" y="229.0" class="val" text-anchor="middle" style="fill:#DB2777">14</text>
<rect x="659" y="256.0" width="38" height="24" rx="5" fill="#FFFFFF" stroke="#DB2777" stroke-width="1.6"/>
<text x="678.0" y="273.0" class="val" text-anchor="middle" style="fill:#DB2777">12</text>
<rect x="715" y="256.0" width="38" height="24" rx="5" fill="#FFFFFF" stroke="#DB2777" stroke-width="1.6"/>
<text x="734.0" y="273.0" class="val" text-anchor="middle" style="fill:#DB2777">9</text>
<polygon points="642.0,246.0 635.5,243.1 635.5,248.9" fill="#DB2777"/>
<text x="706.0" y="324.0" class="lab" text-anchor="middle" style="fill:#DB2777">Equivalent to a size-4 Walsh</text>
<text x="198.0" y="242.0" class="lab2" text-anchor="end" style="fill:#1D4ED8">Butterflies in one step</text>
<text x="198.0" y="259.0" class="lab2" text-anchor="end" style="fill:#1D4ED8">of size-3 Rader</text>
<text x="364.0" y="46.0" class="lab2" text-anchor="middle" style="fill:#6D28D9">Butterflies in one step of size-5 Rader</text>
</svg>
</figure>

The paper also uses a different advanced FFT algorithm that similarly can be broken down into parts that get tensored with each other: [Bluestein’s algorithm](https://en.wikipedia.org/wiki/Bluestein's_FFT_algorithm).

Now, what is a k-dimensional Walsh transform? The simplest definition to understand is: it’s the function that you get by arranging <span data-type="inlineMath" data-latex="2^k" data-display="no" data-evaluate="no">$2^k$</span> numbers into a <span data-type="inlineMath" data-latex="k" data-display="no" data-evaluate="no">$k$</span>\-dimensional hypercube and then applying the <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> matrix along one dimension at a time. But the point here is that we will have an algorithm that can do k-dimensional Walsh transforms - at least if <span data-type="inlineMath" data-latex="k" data-display="no" data-evaluate="no">$k$</span> is large and there’s a heck of a whole lot of transforms that can be run in a batch - _just a little bit faster_.

(*Technically, this is slightly different from what’s formally called a Walsh transform, but the two are equivalent and can be transformed into each other with a simple per-element multiplication layer)*

## Implementing a Walsh with slightly less than O(n \* log(n)) work

Now, let’s focus on the remaining problem. You have a heck of a lot of Walshes, and you want to compute them slightly faster. First, let’s remember what a Walsh is. You have <span data-type="inlineMath" data-latex="2^k" data-display="no" data-evaluate="no">$2^k$</span> values in a <span data-type="inlineMath" data-latex="k" data-display="no" data-evaluate="no">$k$</span>\-dimensional hybercube, and you apply the <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> matrix along one axis (ie. dimension) at a time.

We’ll depict it like this:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 356" width="440" height="356" class="svg-scope-btwbg4">
<title>walsh_one.svg</title>
<style>.svg-scope-btwbg4 text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-btwbg4 .val { font-size: 15px; font-weight: 700 }
.svg-scope-btwbg4 .val2 { font-size: 13px; font-weight: 700 }
.svg-scope-btwbg4 .frame { font-family: "JetBrains Mono", Menlo, Consolas, monospace; font-size: 12.5px; font-weight: 600 }
.svg-scope-btwbg4 .note { font-size: 13px; font-weight: 700 }
.svg-scope-btwbg4 .sign { font-size: 15px; font-weight: 800 }</style>
<rect width="440" height="356" fill="#FFFFFF"/>
<line x1="330" y1="53" x2="330" y2="334" stroke="#A5B4FC" stroke-width="2"/>
<rect x="308" y="26" width="44" height="26" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
<text x="330.0" y="45.0" class="val" text-anchor="middle" style="fill:#1D4ED8">x</text>
<line x1="230" y1="41" x2="300" y2="41" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="306,41 297,36 297,46" fill="#EA580C"/>
<text x="222.0" y="45.0" class="note" text-anchor="end" style="fill:#EA580C">2⁶ = 64 element hypercube</text>
<text x="312.0" y="78.0" class="frame" text-anchor="end" style="fill:#6B7280">000000</text>
<rect x="313" y="96" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="312.0" y="132.0" class="frame" text-anchor="end" style="fill:#6B7280">100000</text>
<rect x="313" y="136" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="312.0" y="172.0" class="frame" text-anchor="end" style="fill:#6B7280">110000</text>
<rect x="313" y="176" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="312.0" y="212.0" class="frame" text-anchor="end" style="fill:#6B7280">111000</text>
<rect x="313" y="216" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="312.0" y="252.0" class="frame" text-anchor="end" style="fill:#6B7280">111100</text>
<rect x="313" y="256" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="312.0" y="292.0" class="frame" text-anchor="end" style="fill:#6B7280">111110</text>
<rect x="313" y="296" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="312.0" y="332.0" class="frame" text-anchor="end" style="fill:#6B7280">111111</text>
</svg>
</figure>

At each point, we track each hypercube’s “type” (the AI paper uses “frame”). The type refers to the “step” along a Walsh that a partially-Walshed hypercube is at. You can add or subtract together hypercubes of the same type, but not of different types. For now, we are representing types via a bitfield, the 1s are the axes that have already been transformed along.

Now, let’s do something that is not yet useful, but is interesting. Let’s say we have two Walshes. One thing that is valid to do is: instead of treating the starting state as <span data-type="inlineMath" data-latex="000…0" data-display="no" data-evaluate="no">$000…0$</span> and the ending state as <span data-type="inlineMath" data-latex="111…1" data-display="no" data-evaluate="no">$111…1$</span>, you can make the starting state whatever you want, as long as the ending state is the exact opposite. Here, we’ll make the starting state <span data-type="inlineMath" data-latex="100…0" data-display="no" data-evaluate="no">$100…0$</span> and the ending state <span data-type="inlineMath" data-latex="011…1" data-display="no" data-evaluate="no">$011…1$</span>:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 356" width="460" height="356" class="svg-scope-btwbg4">
<title>walsh_two.svg</title>
<style>.svg-scope-btwbg4 text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-btwbg4 .val { font-size: 15px; font-weight: 700 }
.svg-scope-btwbg4 .val2 { font-size: 13px; font-weight: 700 }
.svg-scope-btwbg4 .frame { font-family: "JetBrains Mono", Menlo, Consolas, monospace; font-size: 12.5px; font-weight: 600 }
.svg-scope-btwbg4 .note { font-size: 13px; font-weight: 700 }
.svg-scope-btwbg4 .sign { font-size: 15px; font-weight: 800 }</style>
<rect width="460" height="356" fill="#FFFFFF"/>
<line x1="120" y1="53" x2="120" y2="334" stroke="#A5B4FC" stroke-width="2"/>
<line x1="350" y1="53" x2="350" y2="334" stroke="#A5B4FC" stroke-width="2"/>
<rect x="98" y="26" width="44" height="26" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
<text x="120.0" y="45.0" class="val" text-anchor="middle" style="fill:#1D4ED8">x</text>
<rect x="328" y="26" width="44" height="26" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
<text x="350.0" y="45.0" class="val" text-anchor="middle" style="fill:#1D4ED8">y</text>
<text x="102.0" y="78.0" class="frame" text-anchor="end" style="fill:#6B7280">000000</text>
<text x="368.0" y="78.0" class="frame" text-anchor="start" style="fill:#6B7280">100000</text>
<rect x="103" y="96" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="96" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="132.0" class="frame" text-anchor="end" style="fill:#6B7280">100000</text>
<text x="368.0" y="132.0" class="frame" text-anchor="start" style="fill:#6B7280">110000</text>
<rect x="103" y="136" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="136" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="172.0" class="frame" text-anchor="end" style="fill:#6B7280">110000</text>
<text x="368.0" y="172.0" class="frame" text-anchor="start" style="fill:#6B7280">111000</text>
<rect x="103" y="176" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="176" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="212.0" class="frame" text-anchor="end" style="fill:#6B7280">111000</text>
<text x="368.0" y="212.0" class="frame" text-anchor="start" style="fill:#6B7280">111100</text>
<rect x="103" y="216" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="216" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="252.0" class="frame" text-anchor="end" style="fill:#6B7280">111100</text>
<text x="368.0" y="252.0" class="frame" text-anchor="start" style="fill:#6B7280">111110</text>
<rect x="103" y="256" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="256" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="292.0" class="frame" text-anchor="end" style="fill:#6B7280">111110</text>
<text x="368.0" y="292.0" class="frame" text-anchor="start" style="fill:#6B7280">111111</text>
<rect x="103" y="296" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="296" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="332.0" class="frame" text-anchor="end" style="fill:#6B7280">111111</text>
<text x="368.0" y="332.0" class="frame" text-anchor="start" style="fill:#6B7280">011111</text>
</svg>
</figure>

Now, let’s add some more moving parts. We will introduce a “shear” phase that does a series of additions and subtractions, to put X into the position of the Y and vice versa:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 514" width="460" height="514" class="svg-scope-btwbg4">
<title>walsh_shear.svg</title>
<style>.svg-scope-btwbg4 text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-btwbg4 .val { font-size: 15px; font-weight: 700 }
.svg-scope-btwbg4 .val2 { font-size: 13px; font-weight: 700 }
.svg-scope-btwbg4 .frame { font-family: "JetBrains Mono", Menlo, Consolas, monospace; font-size: 12.5px; font-weight: 600 }
.svg-scope-btwbg4 .note { font-size: 13px; font-weight: 700 }
.svg-scope-btwbg4 .sign { font-size: 15px; font-weight: 800 }</style>
<rect width="460" height="514" fill="#FFFFFF"/>
<line x1="120" y1="53" x2="120" y2="492" stroke="#A5B4FC" stroke-width="2"/>
<line x1="350" y1="53" x2="350" y2="492" stroke="#A5B4FC" stroke-width="2"/>
<rect x="98" y="26" width="44" height="26" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
<text x="120.0" y="45.0" class="val" text-anchor="middle" style="fill:#1D4ED8">x</text>
<rect x="328" y="26" width="44" height="26" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
<text x="350.0" y="45.0" class="val" text-anchor="middle" style="fill:#1D4ED8">y</text>
<text x="102.0" y="78.0" class="frame" text-anchor="end" style="fill:#6B7280">100000</text>
<text x="368.0" y="78.0" class="frame" text-anchor="start" style="fill:#6B7280">000000</text>
<rect x="333" y="96" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="368.0" y="132.0" class="frame" text-anchor="start" style="fill:#6B7280">100000</text>
<line x1="128" y1="148" x2="334" y2="148" stroke="#EA580C" stroke-width="2"/>
<polygon points="342,148 333,143 333,153" fill="#EA580C"/>
<circle cx="235.0" cy="148" r="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="1.5"/>
<text x="235.0" y="153.0" class="sign" text-anchor="middle" style="fill:#EA580C">+</text>
<circle cx="120" cy="148" r="3.5" fill="#EA580C"/>
<circle cx="350" cy="148" r="3.5" fill="#EA580C"/>
<line x1="342" y1="178" x2="136" y2="178" stroke="#EA580C" stroke-width="2"/>
<polygon points="128,178 137,173 137,183" fill="#EA580C"/>
<circle cx="235.0" cy="178" r="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="1.5"/>
<text x="235.0" y="183.0" class="sign" text-anchor="middle" style="fill:#EA580C">−</text>
<circle cx="120" cy="178" r="3.5" fill="#EA580C"/>
<circle cx="350" cy="178" r="3.5" fill="#EA580C"/>
<line x1="128" y1="208" x2="334" y2="208" stroke="#EA580C" stroke-width="2"/>
<polygon points="342,208 333,203 333,213" fill="#EA580C"/>
<circle cx="235.0" cy="208" r="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="1.5"/>
<text x="235.0" y="213.0" class="sign" text-anchor="middle" style="fill:#EA580C">+</text>
<circle cx="120" cy="208" r="3.5" fill="#EA580C"/>
<circle cx="350" cy="208" r="3.5" fill="#EA580C"/>
<rect x="98" y="216" width="44" height="22" rx="6" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1.1"/>
<text x="120.0" y="232.0" class="val2" text-anchor="middle" style="fill:#EA580C">−y</text>
<rect x="328" y="216" width="44" height="22" rx="6" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1.1"/>
<text x="350.0" y="232.0" class="val2" text-anchor="middle" style="fill:#EA580C">x</text>
<rect x="103" y="254" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="254" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="290.0" class="frame" text-anchor="end" style="fill:#6B7280">110000</text>
<text x="368.0" y="290.0" class="frame" text-anchor="start" style="fill:#6B7280">000000</text>
<rect x="103" y="294" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="294" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="330.0" class="frame" text-anchor="end" style="fill:#6B7280">111000</text>
<text x="368.0" y="330.0" class="frame" text-anchor="start" style="fill:#6B7280">010000</text>
<rect x="103" y="334" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="334" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="370.0" class="frame" text-anchor="end" style="fill:#6B7280">111100</text>
<text x="368.0" y="370.0" class="frame" text-anchor="start" style="fill:#6B7280">011000</text>
<rect x="103" y="374" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="374" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="410.0" class="frame" text-anchor="end" style="fill:#6B7280">111110</text>
<text x="368.0" y="410.0" class="frame" text-anchor="start" style="fill:#6B7280">011100</text>
<rect x="103" y="414" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<rect x="333" y="414" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="102.0" y="450.0" class="frame" text-anchor="end" style="fill:#6B7280">111111</text>
<text x="368.0" y="450.0" class="frame" text-anchor="start" style="fill:#6B7280">011110</text>
<rect x="333" y="454" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="368.0" y="490.0" class="frame" text-anchor="start" style="fill:#6B7280">011111</text>
</svg>
</figure>

Here, you can already see the goal that we are getting towards. The left value starts at <span data-type="inlineMath" data-latex="100…0" data-display="no" data-evaluate="no">$100…0$</span> and ends at <span data-type="inlineMath" data-latex="111…1" data-display="no" data-evaluate="no">$111…1$</span>, and the right value starts at <span data-type="inlineMath" data-latex="000…0" data-display="no" data-evaluate="no">$000…0$</span> and ends at <span data-type="inlineMath" data-latex="011…1" data-display="no" data-evaluate="no">$011…1$</span>. So in principle, we’re only moving <span data-type="inlineMath" data-latex="2k-2" data-display="no" data-evaluate="no">$2k-2$</span> steps. But there’s a problem: to get the right value to be in a compatible “type” to the left value, we need to flip its first bit to <span data-type="inlineMath" data-latex="1" data-display="no" data-evaluate="no">$1$</span> at some point, and then we need to flip it back to <span data-type="inlineMath" data-latex="0" data-display="no" data-evaluate="no">$0$</span>. So we’re still doing <span data-type="inlineMath" data-latex="2k" data-display="no" data-evaluate="no">$2k$</span> steps. That is what the remaining construction will be fixing.

(We’re also doing extra linear work with the shears, but remember: Walshes are super-linear and linear work is linear, so reasoning purely asymptotically, linear work does not matter)

Here is the full construction. For now, we will track only one of the three shears:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 930 908" width="930" height="908" class="svg-scope-1g445zf">
<title>One shear at h = 5, one pair</title>
<style>.svg-scope-1g445zf text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-1g445zf .head { font-size: 15px; font-weight: 700 }
.svg-scope-1g445zf .val { font-size: 14px; font-weight: 700 }
.svg-scope-1g445zf .val2 { font-size: 12.5px; font-weight: 600 }
.svg-scope-1g445zf .typ { font-size: 11.5px; font-weight: 700; letter-spacing: 0.3px }
.svg-scope-1g445zf .flip { font-size: 12px; font-weight: 700 }
.svg-scope-1g445zf .op { font-size: 12px; font-weight: 700 }
.svg-scope-1g445zf .foot { font-size: 13px; font-weight: 600 }
.svg-scope-1g445zf .num { font-size: 15px; font-weight: 700 }</style>
<rect width="930" height="908" fill="#FFFFFF"/>
<line x1="120" y1="72" x2="120" y2="836" stroke="#BFDBFE" stroke-width="2.4"/>
<line x1="290" y1="72" x2="290" y2="836" stroke="#BAE6FD" stroke-width="2.4"/>
<line x1="460" y1="72" x2="460" y2="836" stroke="#FCD34D" stroke-width="2.4"/>
<line x1="630" y1="72" x2="630" y2="836" stroke="#DDD6FE" stroke-width="2.4"/>
<line x1="800" y1="72" x2="800" y2="836" stroke="#99F6E4" stroke-width="2.4"/>
<text x="120.0" y="30.0" class="head" text-anchor="middle" style="fill:#1D4ED8">X</text>
<text x="290.0" y="30.0" class="head" text-anchor="middle" style="fill:#0369A1">X′ ×6</text>
<text x="460.0" y="30.0" class="head" text-anchor="middle" style="fill:#B45309">c ×6</text>
<text x="630.0" y="30.0" class="head" text-anchor="middle" style="fill:#6D28D9">Y</text>
<text x="800.0" y="30.0" class="head" text-anchor="middle" style="fill:#0F766E">S ×6</text>
<rect x="100.0" y="48" width="40.0" height="24" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
<text x="120.0" y="65.0" class="val" text-anchor="middle" style="fill:#1D4ED8">x</text>
<text x="144.0" y="64.0" class="typ" text-anchor="start" style="fill:#6B7280">D</text>
<rect x="270.0" y="48" width="40.0" height="24" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1.2"/>
<text x="290.0" y="65.0" class="val" text-anchor="middle" style="fill:#0369A1">x′</text>
<text x="314.0" y="64.0" class="typ" text-anchor="start" style="fill:#6B7280">D′</text>
<rect x="440.0" y="48" width="40.0" height="24" rx="6" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.2"/>
<text x="460.0" y="65.0" class="val" text-anchor="middle" style="fill:#B45309">c</text>
<text x="484.0" y="64.0" class="typ" text-anchor="start" style="fill:#6B7280">0</text>
<rect x="610.0" y="48" width="40.0" height="24" rx="6" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.2"/>
<text x="630.0" y="65.0" class="val" text-anchor="middle" style="fill:#6D28D9">y</text>
<text x="654.0" y="64.0" class="typ" text-anchor="start" style="fill:#6B7280">0</text>
<rect x="780.0" y="48" width="40.0" height="24" rx="6" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
<text x="800.0" y="65.0" class="val" text-anchor="middle" style="fill:#0F766E">s</text>
<text x="824.0" y="64.0" class="typ" text-anchor="start" style="fill:#6B7280">0</text>
<line x1="800" y1="100" x2="639" y2="100" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="630,100 639,95 639,105" fill="#EA580C"/>
<circle cx="800" cy="100" r="3.5" fill="#EA580C"/>
<text x="715.0" y="93.0" class="op" text-anchor="middle" style="fill:#EA580C">+½</text>
<rect x="594.4" y="116" width="71.2" height="24" rx="6" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.2"/>
<text x="630.0" y="133.0" class="val2" text-anchor="middle" style="fill:#6D28D9">y + ½Σs</text>
<line x1="460" y1="162" x2="621" y2="162" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="630,162 621,157 621,167" fill="#EA580C"/>
<circle cx="460" cy="162" r="3.5" fill="#EA580C"/>
<text x="545.0" y="155.0" class="op" text-anchor="middle" style="fill:#EA580C">−½(c₁+c₂+c₃−c*)</text>
<rect x="529.8" y="178" width="200.4" height="24" rx="6" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.2"/>
<text x="630.0" y="195.0" class="val2" text-anchor="middle" style="fill:#6D28D9">y + ½Σs − ½(c₁+c₂+c₃−c*)</text>
<rect x="783" y="219" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="800.0" y="234.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+1</text>
<text x="824.0" y="234.0" class="typ" text-anchor="start" style="fill:#6B7280">D′</text>
<line x1="290" y1="260" x2="791" y2="260" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="800,260 791,255 791,265" fill="#EA580C"/>
<circle cx="290" cy="260" r="3.5" fill="#EA580C"/>
<text x="545.0" y="253.0" class="op" text-anchor="middle" style="fill:#EA580C">+</text>
<rect x="768.2" y="276" width="63.6" height="24" rx="6" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
<text x="800.0" y="293.0" class="val2" text-anchor="middle" style="fill:#0F766E">s + x′</text>
<rect x="103" y="317" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="120.0" y="332.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+4</text>
<text x="144.0" y="332.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<rect x="273" y="317" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="290.0" y="332.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+4</text>
<text x="314.0" y="332.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<rect x="443" y="317" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="460.0" y="332.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+5</text>
<text x="484.0" y="332.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<line x1="120" y1="358" x2="451" y2="358" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="460,358 451,353 451,363" fill="#EA580C"/>
<circle cx="120" cy="358" r="3.5" fill="#EA580C"/>
<line x1="290" y1="370" x2="451" y2="370" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="460,370 451,365 451,375" fill="#EA580C"/>
<circle cx="290" cy="370" r="3.5" fill="#EA580C"/>
<text x="375.0" y="351.0" class="op" text-anchor="middle" style="fill:#EA580C">+</text>
<rect x="428.2" y="386" width="63.6" height="24" rx="6" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.2"/>
<text x="460.0" y="403.0" class="val2" text-anchor="middle" style="fill:#B45309">c + Σx</text>
<rect x="443" y="427" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="460.0" y="442.5" class="flip" text-anchor="middle" style="fill:#5B21B6">−5</text>
<text x="484.0" y="442.0" class="typ" text-anchor="start" style="fill:#6B7280">0</text>
<line x1="460" y1="468" x2="621" y2="468" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="630,468 621,463 621,473" fill="#EA580C"/>
<circle cx="460" cy="468" r="3.5" fill="#EA580C"/>
<text x="545.0" y="461.0" class="op" text-anchor="middle" style="fill:#EA580C">+½(c₁+c₂+c₃−c*)</text>
<rect x="552.6" y="484" width="154.8" height="24" rx="6" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.2"/>
<text x="630.0" y="501.0" class="val2" text-anchor="middle" style="fill:#6D28D9">y + ½Σs + x + ½Σx′</text>
<rect x="613" y="525" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="630.0" y="540.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+4</text>
<text x="654.0" y="540.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL-BUT-D</text>
<rect x="783" y="525" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="800.0" y="540.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+3</text>
<text x="824.0" y="540.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL-BUT-D</text>
<line x1="800" y1="566" x2="639" y2="566" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="630,566 639,561 639,571" fill="#EA580C"/>
<circle cx="800" cy="566" r="3.5" fill="#EA580C"/>
<text x="715.0" y="559.0" class="op" text-anchor="middle" style="fill:#EA580C">−½</text>
<rect x="602.0" y="582" width="56.0" height="24" rx="6" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.2"/>
<text x="630.0" y="599.0" class="val2" text-anchor="middle" style="fill:#6D28D9">y + x</text>
<rect x="443" y="623" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="460.0" y="638.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+5</text>
<text x="484.0" y="638.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<line x1="120" y1="664" x2="451" y2="664" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="460,664 451,659 451,669" fill="#EA580C"/>
<circle cx="120" cy="664" r="3.5" fill="#EA580C"/>
<line x1="290" y1="676" x2="451" y2="676" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="460,676 451,671 451,681" fill="#EA580C"/>
<circle cx="290" cy="676" r="3.5" fill="#EA580C"/>
<text x="375.0" y="657.0" class="op" text-anchor="middle" style="fill:#EA580C">−</text>
<rect x="440.0" y="692" width="40.0" height="24" rx="6" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.2"/>
<text x="460.0" y="709.0" class="val2" text-anchor="middle" style="fill:#B45309">c</text>
<rect x="783" y="733" width="34" height="22" rx="5" fill="#EDE9FE" stroke="#8B5CF6" stroke-width="1.6"/>
<text x="800.0" y="748.5" class="flip" text-anchor="middle" style="fill:#5B21B6">+1</text>
<text x="824.0" y="748.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<line x1="290" y1="774" x2="791" y2="774" stroke="#EA580C" stroke-width="1.8"/>
<polygon points="800,774 791,769 791,779" fill="#EA580C"/>
<circle cx="290" cy="774" r="3.5" fill="#EA580C"/>
<text x="545.0" y="767.0" class="op" text-anchor="middle" style="fill:#EA580C">−</text>
<rect x="780.0" y="790" width="40.0" height="24" rx="6" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
<text x="800.0" y="807.0" class="val2" text-anchor="middle" style="fill:#0F766E">s</text>
<rect x="100.0" y="832" width="40.0" height="24" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
<text x="120.0" y="849.0" class="val" text-anchor="middle" style="fill:#1D4ED8">x</text>
<text x="146.0" y="848.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<rect x="270.0" y="832" width="40.0" height="24" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1.2"/>
<text x="290.0" y="849.0" class="val" text-anchor="middle" style="fill:#0369A1">x′</text>
<text x="316.0" y="848.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<rect x="440.0" y="832" width="40.0" height="24" rx="6" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.2"/>
<text x="460.0" y="849.0" class="val" text-anchor="middle" style="fill:#B45309">c</text>
<text x="486.0" y="848.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<rect x="602.0" y="832" width="56.0" height="24" rx="6" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.2"/>
<text x="630.0" y="849.0" class="val" text-anchor="middle" style="fill:#6D28D9">y + x</text>
<text x="664.0" y="848.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL-BUT-D</text>
<rect x="780.0" y="832" width="40.0" height="24" rx="6" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
<text x="800.0" y="849.0" class="val" text-anchor="middle" style="fill:#0F766E">s</text>
<text x="826.0" y="848.0" class="typ" text-anchor="start" style="fill:#6B7280">ALL</text>
<text x="70.0" y="888.0" class="foot" text-anchor="end" style="fill:#6B7280">flips</text>
<text x="120.0" y="888.0" class="num" text-anchor="middle" style="fill:#2C2C2A">4</text>
<text x="290.0" y="888.0" class="num" text-anchor="middle" style="fill:#2C2C2A">4</text>
<text x="460.0" y="888.0" class="num" text-anchor="middle" style="fill:#DC2626">15</text>
<text x="630.0" y="888.0" class="num" text-anchor="middle" style="fill:#2C2C2A">4</text>
<text x="800.0" y="888.0" class="num" text-anchor="middle" style="fill:#2C2C2A">5</text>
</svg>
</figure>

There are several new ingredients here.

**First of all, “types” are no longer just a bitfield of axes**. As it turns out, you can do a Walsh not just by going one axis at a time, but also by going one _direction_ at a time, eg. a diagonal that moves along the first, third and fourth axis simultaneously is a direction.

The main rule is that the directions must be odd-weight and even-intersection. That is, instead of <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span>\-ing each pair of values <span data-type="inlineMath" data-latex="x" data-display="no" data-evaluate="no">$x$</span> and <span data-type="inlineMath" data-latex="y" data-display="no" data-evaluate="no">$y$</span> which differ along only one coordinate in the hypercube, you can choose a direction <span data-type="inlineMath" data-latex="d_i" data-display="no" data-evaluate="no">$d_i$</span>, and <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> each pair <span data-type="inlineMath" data-latex="(x, x \oplus d_i)" data-display="no" data-evaluate="no">$(x, x \oplus d_i)$</span> (that’s xor). The <span data-type="inlineMath" data-latex="d_i" data-display="no" data-evaluate="no">$d_i$</span> must have an odd number of ones, and any <span data-type="inlineMath" data-latex="d_i \land d_j" data-display="no" data-evaluate="no">$d_i \land d_j$</span> (that’s and) must have an even number of ones. (The mathematical term for this pair of criteria is “orthonormal over <span data-type="inlineMath" data-latex="F_2" data-display="no" data-evaluate="no">$F_2$</span>”).

Directions of weight 3 mod 4 must also use <span data-type="inlineMath" data-latex="\sqrt{NOT}^{-1}" data-display="no" data-evaluate="no">$\sqrt{NOT}^{-1}$</span> instead of <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span>.

Introducing non-axis-parallel directions is crucial because over <span data-type="inlineMath" data-latex="d" data-display="no" data-evaluate="no">$d$</span> dimensions, there are only <span data-type="inlineMath" data-latex="d" data-display="no" data-evaluate="no">$d$</span> axis-parallel directions, but once you allow weight-3 directions, there are <span data-type="inlineMath" data-latex="\approx \frac{d³}{6}" data-display="no" data-evaluate="no">$\approx \frac{d³}{6}$</span> of them. This lets us have <span data-type="inlineMath" data-latex="\approx \frac{d³}{6}" data-display="no" data-evaluate="no">$\approx \frac{d³}{6}$</span> <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pairs, and our approach for saving a step on each of those wires (so, <span data-type="inlineMath" data-latex="O(d³)" data-display="no" data-evaluate="no">$O(d³)$</span> savings) involves introducing <span data-type="inlineMath" data-latex="d" data-display="no" data-evaluate="no">$d$</span> “center” wires that will have to incur <span data-type="inlineMath" data-latex="O(d²)" data-display="no" data-evaluate="no">$O(d²)$</span> “extra” steps.

**Second, instead of shearing between each** <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> **and** <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> **directly, we are using go-between wires.**

**Third, we are using some clever geometry to make sure that most of the go-between wires assigned to a particular** <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> **never need to interact with that** <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span>. This is crucial, because each <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pair as assigned gets a direction <span data-type="inlineMath" data-latex="D" data-display="no" data-evaluate="no">$D$</span>, and:

* <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> must start off with type <span data-type="inlineMath" data-latex="D" data-display="no" data-evaluate="no">$D$</span>
* <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> must end with type “everything but <span data-type="inlineMath" data-latex="D" data-display="no" data-evaluate="no">$D$</span>”. Hence, to avoid “going backwards”, <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> can never have a type containing <span data-type="inlineMath" data-latex="D" data-display="no" data-evaluate="no">$D$</span>
* The go-betweens must thus interact with <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> at a point where they have a type not containing D. Hence, if we want to avoid “going backwards”, these go-betweens can never share a type with <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span>, and so can never directly interact with <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span>

The solution is to create two types of go-betweens, called **side wires** and **center wires**. Roughly, center wires are a small number of wires that carry a lot, but not all, of the information about <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span>, and side wires apply the corrections.

For each <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pair, there is one side wire for every other direction that is orthogonal to that pair (ie. intersects along 0 or 2 axes). There are only <span data-type="inlineMath" data-latex="d+1" data-display="no" data-evaluate="no">$d+1$</span> center wires: one for each dimension (ie. axis), plus one *global* center wire.

The problem we are solving: how to add <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> to <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span>?

The solution:

* We feed all <span data-type="inlineMath" data-latex="\approx \frac{d³}{6}" data-display="no" data-evaluate="no">$\approx \frac{d³}{6}$</span> <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> values into the <span data-type="inlineMath" data-latex="d+1" data-display="no" data-evaluate="no">$d+1$</span> center wires
* We then push values from the center wires into the <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> values, paying the cost of going back and forth between types
* We compensate for the inherent imperfection in representing <span data-type="inlineMath" data-latex="\approx \frac{d³}{6}" data-display="no" data-evaluate="no">$\approx \frac{d³}{6}$</span> values in <span data-type="inlineMath" data-latex="d+1" data-display="no" data-evaluate="no">$d+1$</span> values via the side wires

In the first <span data-type="inlineMath" data-latex="d" data-display="no" data-evaluate="no">$d$</span> center wires, the k’th wire gets the <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> value from each direction that contains axis <span data-type="inlineMath" data-latex="k" data-display="no" data-evaluate="no">$k$</span>. The last wire gets all <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> values. Thus, in total, for example, if we take the <span data-type="inlineMath" data-latex="d=5" data-display="no" data-evaluate="no">$d=5$</span> case, <span data-type="inlineMath" data-latex="c_1" data-display="no" data-evaluate="no">$c_1$</span> gets the X values from directions <span data-type="inlineMath" data-latex="123, 124, 125, 134, 135, 145" data-display="no" data-evaluate="no">$123, 124, 125, 134, 135, 145$</span> (here, “123” is the direction that goes along the first, second and third dimension), and the final <span data-type="inlineMath" data-latex="c_*" data-display="no" data-evaluate="no">$c_*$</span> wire gets all ten directions.

Then, if you want to recover just the value for direction <span data-type="inlineMath" data-latex="123" data-display="no" data-evaluate="no">$123$</span>, you do:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" width="592.7" height="204.3" viewBox="0 -1014.9 29634.8 10214.9">
<title>Recovering the value for direction 123</title>
<desc>One half times the quantity c1 plus c2 plus c3 minus c-star, plus or minus the sides. This equals one half times the quantity: red 123 plus 124 plus 125 plus 134 plus 135 plus 145, plus green 123 plus 124 plus 125 plus 234 plus 235 plus 245, plus blue 123 plus 134 plus 135 plus 234 plus 235 plus 345, minus brown 123 minus 124 minus 125 minus 134 minus 135 minus 145 minus 234 minus 235 minus 245 minus 345, minus purple 124 minus 125 minus 134 minus 135 minus 234 minus 235.</desc>
<g stroke="currentColor" fill="currentColor" stroke-width="0" transform="scale(1,-1)">
  <g transform="translate(1355.8,0.0)"><g data-mml-node="mfrac"><g data-mml-node="mn" transform="translate(220,394) scale(0.707)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/></g><g data-mml-node="mn" transform="translate(220,-345) scale(0.707)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/></g><rect width="553.6" height="60" x="120" y="220"/></g><g data-mml-node="mo" transform="translate(1015.8,0)"><path data-c="2217" d="M229 286Q216 420 216 436Q216 454 240 464Q241 464 245 464T251 465Q263 464 273 456T283 436Q283 419 277 356T270 286L328 328Q384 369 389 372T399 375Q412 375 423 365T435 338Q435 325 425 315Q420 312 357 282T289 250L355 219L425 184Q434 175 434 161Q434 146 425 136T401 125Q393 125 383 131T328 171L270 213Q283 79 283 63Q283 53 276 44T250 35Q231 35 224 44T216 63Q216 80 222 143T229 213L171 171Q115 130 110 127Q106 124 100 124Q87 124 76 134T64 161Q64 166 64 169T67 175T72 181T81 188T94 195T113 204T138 215T170 230T210 250L74 315Q65 324 65 338Q65 353 74 363T98 374Q106 374 116 368T171 328L229 286Z"/></g><g data-mml-node="mo" transform="translate(1738,0)"><path data-c="28" d="M94 250Q94 319 104 381T127 488T164 576T202 643T244 695T277 729T302 750H315H319Q333 750 333 741Q333 738 316 720T275 667T226 581T184 443T167 250T184 58T225 -81T274 -167T316 -220T333 -241Q333 -250 318 -250H315H302L274 -226Q180 -141 137 -14T94 250Z"/></g><g data-mml-node="msub" transform="translate(2127,0)"><g data-mml-node="mi"><path data-c="1D450" d="M34 159Q34 268 120 355T306 442Q362 442 394 418T427 355Q427 326 408 306T360 285Q341 285 330 295T319 325T330 359T352 380T366 386H367Q367 388 361 392T340 400T306 404Q276 404 249 390Q228 381 206 359Q162 315 142 235T121 119Q121 73 147 50Q169 26 205 26H209Q321 26 394 111Q403 121 406 121Q410 121 419 112T429 98T420 83T391 55T346 25T282 0T202 -11Q127 -11 81 37T34 159Z"/></g><g data-mml-node="mn" transform="translate(466,-150) scale(0.707)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/></g></g><g data-mml-node="mo" transform="translate(3218.8,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="msub" transform="translate(4219,0)"><g data-mml-node="mi"><path data-c="1D450" d="M34 159Q34 268 120 355T306 442Q362 442 394 418T427 355Q427 326 408 306T360 285Q341 285 330 295T319 325T330 359T352 380T366 386H367Q367 388 361 392T340 400T306 404Q276 404 249 390Q228 381 206 359Q162 315 142 235T121 119Q121 73 147 50Q169 26 205 26H209Q321 26 394 111Q403 121 406 121Q410 121 419 112T429 98T420 83T391 55T346 25T282 0T202 -11Q127 -11 81 37T34 159Z"/></g><g data-mml-node="mn" transform="translate(466,-150) scale(0.707)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/></g></g><g data-mml-node="mo" transform="translate(5310.8,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="msub" transform="translate(6311,0)"><g data-mml-node="mi"><path data-c="1D450" d="M34 159Q34 268 120 355T306 442Q362 442 394 418T427 355Q427 326 408 306T360 285Q341 285 330 295T319 325T330 359T352 380T366 386H367Q367 388 361 392T340 400T306 404Q276 404 249 390Q228 381 206 359Q162 315 142 235T121 119Q121 73 147 50Q169 26 205 26H209Q321 26 394 111Q403 121 406 121Q410 121 419 112T429 98T420 83T391 55T346 25T282 0T202 -11Q127 -11 81 37T34 159Z"/></g><g data-mml-node="mn" transform="translate(466,-150) scale(0.707)"><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z"/></g></g><g data-mml-node="mo" transform="translate(7402.8,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="msub" transform="translate(8403,0)"><g data-mml-node="mi"><path data-c="1D450" d="M34 159Q34 268 120 355T306 442Q362 442 394 418T427 355Q427 326 408 306T360 285Q341 285 330 295T319 325T330 359T352 380T366 386H367Q367 388 361 392T340 400T306 404Q276 404 249 390Q228 381 206 359Q162 315 142 235T121 119Q121 73 147 50Q169 26 205 26H209Q321 26 394 111Q403 121 406 121Q410 121 419 112T429 98T420 83T391 55T346 25T282 0T202 -11Q127 -11 81 37T34 159Z"/></g><g data-mml-node="mo" transform="translate(466,-150) scale(0.707)"><path data-c="2217" d="M229 286Q216 420 216 436Q216 454 240 464Q241 464 245 464T251 465Q263 464 273 456T283 436Q283 419 277 356T270 286L328 328Q384 369 389 372T399 375Q412 375 423 365T435 338Q435 325 425 315Q420 312 357 282T289 250L355 219L425 184Q434 175 434 161Q434 146 425 136T401 125Q393 125 383 131T328 171L270 213Q283 79 283 63Q283 53 276 44T250 35Q231 35 224 44T216 63Q216 80 222 143T229 213L171 171Q115 130 110 127Q106 124 100 124Q87 124 76 134T64 161Q64 166 64 169T67 175T72 181T81 188T94 195T113 204T138 215T170 230T210 250L74 315Q65 324 65 338Q65 353 74 363T98 374Q106 374 116 368T171 328L229 286Z"/></g></g><g data-mml-node="mo" transform="translate(9494.8,0)"><path data-c="B1" d="M56 320T56 333T70 353H369V502Q369 651 371 655Q376 666 388 666Q402 666 405 654T409 596V500V353H707Q722 345 722 333Q722 320 707 313H409V40H707Q722 32 722 20T707 0H70Q56 7 56 20T70 40H369V313H70Q56 320 56 333Z"/></g><g data-mml-node="mi" transform="translate(10495,0)"><path data-c="1D460" d="M131 289Q131 321 147 354T203 415T300 442Q362 442 390 415T419 355Q419 323 402 308T364 292Q351 292 340 300T328 326Q328 342 337 354T354 372T367 378Q368 378 368 379Q368 382 361 388T336 399T297 405Q249 405 227 379T204 326Q204 301 223 291T278 274T330 259Q396 230 396 163Q396 135 385 107T352 51T289 7T195 -10Q118 -10 86 19T53 87Q53 126 74 143T118 160Q133 160 146 151T160 120Q160 94 142 76T111 58Q109 57 108 57T107 55Q108 52 115 47T146 34T201 27Q237 27 263 38T301 66T318 97T323 122Q323 150 302 164T254 181T195 196T148 231Q131 256 131 289Z"/></g><g data-mml-node="mi" transform="translate(10964,0)"><path data-c="1D456" d="M184 600Q184 624 203 642T247 661Q265 661 277 649T290 619Q290 596 270 577T226 557Q211 557 198 567T184 600ZM21 287Q21 295 30 318T54 369T98 420T158 442Q197 442 223 419T250 357Q250 340 236 301T196 196T154 83Q149 61 149 51Q149 26 166 26Q175 26 185 29T208 43T235 78T260 137Q263 149 265 151T282 153Q302 153 302 143Q302 135 293 112T268 61T223 11T161 -11Q129 -11 102 10T74 74Q74 91 79 106T122 220Q160 321 166 341T173 380Q173 404 156 404H154Q124 404 99 371T61 287Q60 286 59 284T58 281T56 279T53 278T49 278T41 278H27Q21 284 21 287Z"/></g><g data-mml-node="mi" transform="translate(11309,0)"><path data-c="1D451" d="M366 683Q367 683 438 688T511 694Q523 694 523 686Q523 679 450 384T375 83T374 68Q374 26 402 26Q411 27 422 35Q443 55 463 131Q469 151 473 152Q475 153 483 153H487H491Q506 153 506 145Q506 140 503 129Q490 79 473 48T445 8T417 -8Q409 -10 393 -10Q359 -10 336 5T306 36L300 51Q299 52 296 50Q294 48 292 46Q233 -10 172 -10Q117 -10 75 30T33 157Q33 205 53 255T101 341Q148 398 195 420T280 442Q336 442 364 400Q369 394 369 396Q370 400 396 505T424 616Q424 629 417 632T378 637H357Q351 643 351 645T353 664Q358 683 366 683ZM352 326Q329 405 277 405Q242 405 210 374T160 293Q131 214 119 129Q119 126 119 118T118 106Q118 61 136 44T179 26Q233 26 290 98L298 109L352 326Z"/></g><g data-mml-node="mi" transform="translate(11829,0)"><path data-c="1D452" d="M39 168Q39 225 58 272T107 350T174 402T244 433T307 442H310Q355 442 388 420T421 355Q421 265 310 237Q261 224 176 223Q139 223 138 221Q138 219 132 186T125 128Q125 81 146 54T209 26T302 45T394 111Q403 121 406 121Q410 121 419 112T429 98T420 82T390 55T344 24T281 -1T205 -11Q126 -11 83 42T39 168ZM373 353Q367 405 305 405Q272 405 244 391T199 357T170 316T154 280T149 261Q149 260 169 260Q282 260 327 284T373 353Z"/></g><g data-mml-node="mi" transform="translate(12295,0)"><path data-c="1D460" d="M131 289Q131 321 147 354T203 415T300 442Q362 442 390 415T419 355Q419 323 402 308T364 292Q351 292 340 300T328 326Q328 342 337 354T354 372T367 378Q368 378 368 379Q368 382 361 388T336 399T297 405Q249 405 227 379T204 326Q204 301 223 291T278 274T330 259Q396 230 396 163Q396 135 385 107T352 51T289 7T195 -10Q118 -10 86 19T53 87Q53 126 74 143T118 160Q133 160 146 151T160 120Q160 94 142 76T111 58Q109 57 108 57T107 55Q108 52 115 47T146 34T201 27Q237 27 263 38T301 66T318 97T323 122Q323 150 302 164T254 181T195 196T148 231Q131 256 131 289Z"/></g><g data-mml-node="mo" transform="translate(12764,0)"><path data-c="29" d="M60 749L64 750Q69 750 74 750H86L114 726Q208 641 251 514T294 250Q294 182 284 119T261 12T224 -76T186 -143T145 -194T113 -227T90 -246Q87 -249 86 -250H74Q66 -250 63 -250T58 -247T55 -238Q56 -237 66 -225Q221 -64 221 250T66 725Q56 737 55 738Q55 746 60 749Z"/></g></g>
  <g transform="translate(300.0,-2000.0)"><g data-mml-node="mo"><path data-c="3D" d="M56 347Q56 360 70 367H707Q722 359 722 347Q722 336 708 328L390 327H72Q56 332 56 347ZM56 153Q56 168 72 173H708Q722 163 722 153Q722 140 707 133H70Q56 140 56 153Z"/></g><g data-mml-node="mfrac" transform="translate(1055.8,0)"><g data-mml-node="mn" transform="translate(220,394) scale(0.707)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/></g><g data-mml-node="mn" transform="translate(220,-345) scale(0.707)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/></g><rect width="553.6" height="60" x="120" y="220"/></g><g data-mml-node="mo" transform="translate(2071.6,0)"><path data-c="2217" d="M229 286Q216 420 216 436Q216 454 240 464Q241 464 245 464T251 465Q263 464 273 456T283 436Q283 419 277 356T270 286L328 328Q384 369 389 372T399 375Q412 375 423 365T435 338Q435 325 425 315Q420 312 357 282T289 250L355 219L425 184Q434 175 434 161Q434 146 425 136T401 125Q393 125 383 131T328 171L270 213Q283 79 283 63Q283 53 276 44T250 35Q231 35 224 44T216 63Q216 80 222 143T229 213L171 171Q115 130 110 127Q106 124 100 124Q87 124 76 134T64 161Q64 166 64 169T67 175T72 181T81 188T94 195T113 204T138 215T170 230T210 250L74 315Q65 324 65 338Q65 353 74 363T98 374Q106 374 116 368T171 328L229 286Z"/></g><g data-mml-node="mo" transform="translate(2793.8,0)"><path data-c="28" d="M94 250Q94 319 104 381T127 488T164 576T202 643T244 695T277 729T302 750H315H319Q333 750 333 741Q333 738 316 720T275 667T226 581T184 443T167 250T184 58T225 -81T274 -167T316 -220T333 -241Q333 -250 318 -250H315H302L274 -226Q180 -141 137 -14T94 250Z"/></g><g data-mml-node="mstyle" fill="red" stroke="red" transform="translate(3182.8,0)"><g data-mml-node="mn"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(1722.2,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(2722.4,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(4444.7,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(5444.9,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(7167.1,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(8167.3,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(9889.6,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(10889.8,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(12612,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(13612.2,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g></g></g>
  <g transform="translate(2704.8,-3700.0)"><g data-mml-node="mo"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mstyle" fill="green" stroke="green" transform="translate(778,0)"><g data-mml-node="mn"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(1722.2,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(2722.4,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(4444.7,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(5444.9,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(7167.1,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(8167.3,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(9889.6,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(10889.8,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(12612,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(13612.2,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g></g></g>
  <g transform="translate(2704.8,-5400.0)"><g data-mml-node="mo"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mstyle" fill="blue" stroke="blue" transform="translate(778,0)"><g data-mml-node="mn"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(1722.2,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(2722.4,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(4444.7,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(5444.9,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(7167.1,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(8167.3,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(9889.6,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(10889.8,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(12612,0)"><path data-c="2B" d="M56 237T56 250T70 270H369V420L370 570Q380 583 389 583Q402 583 409 568V270H707Q722 262 722 250T707 230H409V-68Q401 -82 391 -82H389H387Q375 -82 369 -68V230H70Q56 237 56 250Z"/></g><g data-mml-node="mn" transform="translate(13612.2,0)"><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g></g></g>
  <g transform="translate(2704.8,-7100.0)"><g data-mml-node="mo"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mstyle" fill="brown" stroke="brown" transform="translate(778,0)"><g data-mml-node="mn"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(1722.2,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(2722.4,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(4444.7,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(5444.9,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(7167.1,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(8167.3,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(9889.6,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(10889.8,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(12612,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(13612.2,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(15334.4,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(16334.7,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(18056.9,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(19057.1,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(20779.3,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(21779.6,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(23501.8,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(24502,0)"><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g></g></g>
  <g transform="translate(2704.8,-8800.0)"><g data-mml-node="mo"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mstyle" fill="purple" stroke="purple" transform="translate(778,0)"><g data-mml-node="mn"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(1722.2,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(2722.4,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(4444.7,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(5444.9,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(7167.1,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(8167.3,0)"><path data-c="31" d="M213 578L200 573Q186 568 160 563T102 556H83V602H102Q149 604 189 617T245 641T273 663Q275 666 285 666Q294 666 302 660V361L303 61Q310 54 315 52T339 48T401 46H427V0H416Q395 3 257 3Q121 3 100 0H88V46H114Q136 46 152 46T177 47T193 50T201 52T207 57T213 61V578Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(9889.6,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(10889.8,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="34" d="M462 0Q444 3 333 3Q217 3 199 0H190V46H221Q241 46 248 46T265 48T279 53T286 61Q287 63 287 115V165H28V211L179 442Q332 674 334 675Q336 677 355 677H373L379 671V211H471V165H379V114Q379 73 379 66T385 54Q393 47 442 46H471V0H462ZM293 211V545L74 212L183 211H293Z" transform="translate(1000,0)"/></g><g data-mml-node="mo" transform="translate(12612,0)"><path data-c="2212" d="M84 237T84 250T98 270H679Q694 262 694 250T679 230H98Q84 237 84 250Z"/></g><g data-mml-node="mn" transform="translate(13612.2,0)"><path data-c="32" d="M109 429Q82 429 66 447T50 491Q50 562 103 614T235 666Q326 666 387 610T449 465Q449 422 429 383T381 315T301 241Q265 210 201 149L142 93L218 92Q375 92 385 97Q392 99 409 186V189H449V186Q448 183 436 95T421 3V0H50V19V31Q50 38 56 46T86 81Q115 113 136 137Q145 147 170 174T204 211T233 244T261 278T284 308T305 340T320 369T333 401T340 431T343 464Q343 527 309 573T212 619Q179 619 154 602T119 569T109 550Q109 549 114 549Q132 549 151 535T170 489Q170 464 154 447T109 429Z"/><path data-c="33" d="M127 463Q100 463 85 480T69 524Q69 579 117 622T233 665Q268 665 277 664Q351 652 390 611T430 522Q430 470 396 421T302 350L299 348Q299 347 308 345T337 336T375 315Q457 262 457 175Q457 96 395 37T238 -22Q158 -22 100 21T42 130Q42 158 60 175T105 193Q133 193 151 175T169 130Q169 119 166 110T159 94T148 82T136 74T126 70T118 67L114 66Q165 21 238 21Q293 21 321 74Q338 107 338 175V195Q338 290 274 322Q259 328 213 329L171 330L168 332Q166 335 166 348Q166 366 174 366Q202 366 232 371Q266 376 294 413T322 525V533Q322 590 287 612Q265 626 240 626Q208 626 181 615T143 592T132 580H135Q138 579 143 578T153 573T165 566T175 555T183 540T186 520Q186 498 172 481T127 463Z" transform="translate(500,0)"/><path data-c="35" d="M164 157Q164 133 148 117T109 101H102Q148 22 224 22Q294 22 326 82Q345 115 345 210Q345 313 318 349Q292 382 260 382H254Q176 382 136 314Q132 307 129 306T114 304Q97 304 95 310Q93 314 93 485V614Q93 664 98 664Q100 666 102 666Q103 666 123 658T178 642T253 634Q324 634 389 662Q397 666 402 666Q410 666 410 648V635Q328 538 205 538Q174 538 149 544L139 546V374Q158 388 169 396T205 412T256 420Q337 420 393 355T449 201Q449 109 385 44T229 -22Q148 -22 99 32T50 154Q50 178 61 192T84 210T107 214Q132 214 148 197T164 157Z" transform="translate(1000,0)"/></g></g><g data-mml-node="mo" transform="translate(15890.2,0)"><path data-c="29" d="M60 749L64 750Q69 750 74 750H86L114 726Q208 641 251 514T294 250Q294 182 284 119T261 12T224 -76T186 -143T145 -194T113 -227T90 -246Q87 -249 86 -250H74Q66 -250 63 -250T58 -247T55 -238Q56 -237 66 -225Q221 -64 221 250T66 725Q56 737 55 738Q55 746 60 749Z"/></g></g>
</g>
</svg>
</figure>

<span style="color: #3C3C3C">Sides with zero intersecting axes get a plus, sides with two intersecting axes get a minus. In this example (five dimensions), zero intersection is not possible so all sides get subtracted, with six or more dimensions it becomes possible so some sides will get added.</span>

<span style="color: #3C3C3C">And that whole expression equals:</span>

<span data-type="inlineMath" data-latex="= \frac{1}{2} * 2 * 123 \\ = 123" data-display="no" data-evaluate="no">$= \frac{1}{2} * 2 * 123 \\ = 123$</span>

<span style="color: #3C3C3C">Now, to do this adding and subtracting inside of a gadget where we can “borrow” wires that are themselves values we are computing over, we do a standard reversible-computing trick: if some go-between wire s has a pre-existing value you don’t know, and you want to use it to add x to wire y, then you first subtract s from y, then add x to s, then add s to y, then subtract x from s:</span>

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" width="700" height="480" viewBox="0 0 700 480" font-family="Helvetica, Arial, sans-serif">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#ff9100"/>
    </marker>
  </defs>
  <rect width="700" height="480" fill="#ffffff"/>
  <g stroke-width="4" stroke-linecap="round">
    <line x1="120" y1="55" x2="120" y2="450" stroke="#00acc1"/>
    <line x1="350" y1="55" x2="350" y2="450" stroke="#e0a800"/>
    <line x1="580" y1="55" x2="580" y2="450" stroke="#43a047"/>
  </g>
  <g font-size="24" font-weight="bold" text-anchor="middle">
    <text x="120" y="35" fill="#00acc1">x</text>
    <text x="350" y="35" fill="#e0a800">s</text>
    <text x="580" y="35" fill="#43a047">y</text>
  </g>
  <g font-size="15">
    <text x="130" y="80" fill="#00acc1">x<tspan font-size="11" dy="3">in</tspan></text>
    <text x="360" y="80" fill="#e0a800">s<tspan font-size="11" dy="3">in</tspan></text>
    <text x="590" y="80" fill="#43a047">y<tspan font-size="11" dy="3">in</tspan></text>
    <text x="590" y="130" fill="#43a047">y<tspan font-size="11" dy="3">in</tspan><tspan dy="-3"> − s</tspan><tspan font-size="11" dy="3">in</tspan></text>
    <text x="360" y="220" fill="#e0a800">s<tspan font-size="11" dy="3">in</tspan><tspan dy="-3"> + x</tspan><tspan font-size="11" dy="3">in</tspan></text>
    <text x="590" y="310" fill="#43a047">y<tspan font-size="11" dy="3">in</tspan><tspan dy="-3"> + x</tspan><tspan font-size="11" dy="3">in</tspan></text>
    <text x="360" y="400" fill="#e0a800">s<tspan font-size="11" dy="3">in</tspan></text>
  </g>
  <g>
    <line x1="350" y1="105" x2="576" y2="105" stroke="#ff9100" stroke-width="3" marker-end="url(#arrow)"/>
    <circle cx="350" cy="105" r="7" fill="#ff9100"/>
    <text x="463" y="92" font-size="19" text-anchor="middle">
      <tspan fill="#43a047" font-weight="bold">y</tspan><tspan fill="#cccccc"> -= </tspan><tspan fill="#e0a800" font-weight="bold">s</tspan>
    </text>
  </g>
  <g>
    <line x1="120" y1="195" x2="346" y2="195" stroke="#ff9100" stroke-width="3" marker-end="url(#arrow)"/>
    <circle cx="120" cy="195" r="7" fill="#ff9100"/>
    <text x="233" y="182" font-size="19" text-anchor="middle">
      <tspan fill="#e0a800" font-weight="bold">s</tspan><tspan fill="#cccccc"> += </tspan><tspan fill="#00acc1" font-weight="bold">x</tspan>
    </text>
  </g>
  <g>
    <line x1="350" y1="285" x2="576" y2="285" stroke="#ff9100" stroke-width="3" marker-end="url(#arrow)"/>
    <circle cx="350" cy="285" r="7" fill="#ff9100"/>
    <text x="463" y="272" font-size="19" text-anchor="middle">
      <tspan fill="#43a047" font-weight="bold">y</tspan><tspan fill="#cccccc"> += </tspan><tspan fill="#e0a800" font-weight="bold">s</tspan>
    </text>
  </g>
  <g>
    <line x1="120" y1="375" x2="346" y2="375" stroke="#ff9100" stroke-width="3" marker-end="url(#arrow)"/>
    <circle cx="120" cy="375" r="7" fill="#ff9100"/>
    <text x="233" y="362" font-size="19" text-anchor="middle">
      <tspan fill="#e0a800" font-weight="bold">s</tspan><tspan fill="#cccccc"> -= </tspan><tspan fill="#00acc1" font-weight="bold">x</tspan>
    </text>
  </g>
</svg>
</figure>

The diagram further above is basically this, except with the role of <span data-type="inlineMath" data-latex="s" data-display="no" data-evaluate="no">$s$</span> split between <span data-type="inlineMath" data-latex="S" data-display="no" data-evaluate="no">$S$</span> wires and <span data-type="inlineMath" data-latex="C" data-display="no" data-evaluate="no">$C$</span> wires.

<span style="color: #3C3C3C">What have we done here?</span>

<span style="color: #3C3C3C">We have added</span> <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> <span style="color: #3C3C3C">into</span> <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> <span style="color: #3C3C3C">through a combination of center wires and side wires. Each side wire never shares a type with</span> <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span><span style="color: #3C3C3C">. It only shares a type with *a different*</span> <span data-type="inlineMath" data-latex="X’" data-display="no" data-evaluate="no">$X’$</span><span style="color: #3C3C3C">, that is perpendicular to the</span> <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> <span style="color: #3C3C3C">we are focusing on. Hence, if</span> <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> has direction <span data-type="inlineMath" data-latex="D" data-display="no" data-evaluate="no">$D$</span>, <span style="color: #3C3C3C">the side wire’s path is: 0 → D → ALL-BUT-D → ALL, which is a valid “path” for a Walsh. The center wires have to go back and forth between type 0 and type ALL, but that’s fine because there are</span> <span data-type="inlineMath" data-latex="d+1" data-display="no" data-evaluate="no">$d+1$</span> <span style="color: #3C3C3C">center wires for</span> <span data-type="inlineMath" data-latex="\approx \frac{d³}{6}" data-display="no" data-evaluate="no">$\approx \frac{d³}{6}$</span> <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pairs.

Thus, in total, we have “wasted” <span data-type="inlineMath" data-latex="2d(d+1)" data-display="no" data-evaluate="no">$2d(d+1)$</span> extra steps moving the center wires back and forth between types, and gained two steps among each <span data-type="inlineMath" data-latex="\approx \frac{d³}{6}" data-display="no" data-evaluate="no">$\approx \frac{d³}{6}$</span> <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pairs. And so, it seems like we win: we’ve done <span data-type="inlineMath" data-latex="N" data-display="no" data-evaluate="no">$N$</span> Walshes with <span data-type="inlineMath" data-latex="O(N)" data-display="no" data-evaluate="no">$O(N)$</span> linear work plus slightly-less-than-<span data-type="inlineMath" data-latex="N" data-display="no" data-evaluate="no">$N$</span> nonlinear work.

To wrap this up, there are two further steps we have to take.

First, the above was one shear. To do a genuine swap <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> to <span data-type="inlineMath" data-latex="(-Y, X)" data-display="no" data-evaluate="no">$(-Y, X)$</span>, we need to do three shears.

Here is how we do this. Instead of giving each <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pair a direction <span data-type="inlineMath" data-latex="D" data-display="no" data-evaluate="no">$D$</span>, we arrange the dimensions into a cube, and give each pair a triplet <span style="font-family: IBM Plex Mono, monospace">(D<sub>1</sub>, D<sub>2</sub>, D<sub>3</sub>)</span>. Then, to do the three shears, we “tensor” the operation. We arrange all the directions that a pair needs to move through in a cube. We start <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> with type <span style="font-family: IBM Plex Mono, monospace">(D<sub>1</sub> x D<sub>2</sub> x D<sub>3</sub>)</span>, and <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> and <span data-type="inlineMath" data-latex="S" data-display="no" data-evaluate="no">$S$</span> (each side wire) both at zero:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 692 288" width="503" class="svg-scope-12owqhb">
<title>types_0.svg</title>
<style>.svg-scope-12owqhb text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-12owqhb .h { font-size: 18px; font-weight: 700 }
.svg-scope-12owqhb .t { font-size: 13px; font-weight: 600 }
.svg-scope-12owqhb .g { font-size: 13px; font-weight: 700 }</style>
<rect width="692" height="288" fill="#FFFFFF"/>
<text x="112.0" y="34.0" class="h" text-anchor="middle" style="fill:#1D4ED8">X</text>
<rect x="40" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="112.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">D₁×D₂×D₃</text>
<text x="346.0" y="34.0" class="h" text-anchor="middle" style="fill:#6D28D9">Y</text>
<rect x="274" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="346.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">0</text>
<text x="580.0" y="34.0" class="h" text-anchor="middle" style="fill:#0F766E">S</text>
<rect x="508" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="580.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">0</text>
</svg>
</figure>

In the first shear, the direction of movement is <span style="font-family: IBM Plex Mono, monospace">(something x D<sub>2</sub> x D<sub>3</sub>)</span>. Thus, at the end of the first shear, here are the new types:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 692 288" width="692" height="288" class="svg-scope-12owqhb">
<title>types_1.svg</title>
<style>.svg-scope-12owqhb text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-12owqhb .h { font-size: 18px; font-weight: 700 }
.svg-scope-12owqhb .t { font-size: 13px; font-weight: 600 }
.svg-scope-12owqhb .g { font-size: 13px; font-weight: 700 }</style>
<rect width="692" height="288" fill="#FFFFFF"/>
<text x="112.0" y="34.0" class="h" text-anchor="middle" style="fill:#1D4ED8">X</text>
<rect x="40" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="76" width="24" height="24" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="112.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">ALL×D₂×D₃</text>
<line x1="146.0" y1="54" x2="76.0" y2="88.0" stroke="#15803D" stroke-width="1.6"/>
<circle cx="76.0" cy="88.0" r="3" fill="#15803D"/>
<text x="146.0" y="48.0" class="g" text-anchor="middle" style="fill:#15803D">single step</text>
<text x="346.0" y="34.0" class="h" text-anchor="middle" style="fill:#6D28D9">Y</text>
<rect x="274" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="346.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">ALL-BUT-D₁ × D₂×D₃</text>
<text x="580.0" y="34.0" class="h" text-anchor="middle" style="fill:#0F766E">S</text>
<rect x="508" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="100" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="124" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="148" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="172" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="196" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="580.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">ALL×D₂×D₃</text>
</svg>
</figure>

Or in other words:

* <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> and <span data-type="inlineMath" data-latex="S" data-display="no" data-evaluate="no">$S$</span> have type <span style="font-family: IBM Plex Mono, monospace">(ALL x D<sub>2</sub> x D<sub>3</sub>)</span> (in this example, 6 of 216 steps done)
* <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> has type <span style="font-family: IBM Plex Mono, monospace">(ALL-BUT-D<sub>1</sub> x D<sub>2</sub> x D<sub>3</sub>)</span> (in this example, 5 of 216 steps done)

For the second shear, we will need new side wires, because we need side wires that start from type 0. The direction of movement is (ALL x something x D<sub>3</sub>), so each “step” expands out into <span data-type="inlineMath" data-latex="d" data-display="no" data-evaluate="no">$d$</span> steps (in this example, 6). At the end of the second shear, here are the new types:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 692 288" width="692" height="288" class="svg-scope-12owqhb">
<title>types_2.svg</title>
<style>.svg-scope-12owqhb text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-12owqhb .h { font-size: 18px; font-weight: 700 }
.svg-scope-12owqhb .t { font-size: 13px; font-weight: 600 }
.svg-scope-12owqhb .g { font-size: 13px; font-weight: 700 }</style>
<rect width="692" height="288" fill="#FFFFFF"/>
<text x="112.0" y="34.0" class="h" text-anchor="middle" style="fill:#1D4ED8">X</text>
<rect x="40" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="100" width="24" height="24" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="100" width="24" height="24" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="100" width="24" height="24" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="100" width="24" height="24" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="100" width="24" height="24" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="100" width="24" height="24" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="64" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="88" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="112" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="136" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="160" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="40" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="112.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">ALL×ALL×D₃</text>
<line x1="229" y1="54" x2="184" y2="112.0" stroke="#15803D" stroke-width="1.6"/>
<circle cx="184" cy="112.0" r="3" fill="#15803D"/>
<text x="229.0" y="48.0" class="g" text-anchor="middle" style="fill:#15803D">single step</text>
<text x="346.0" y="34.0" class="h" text-anchor="middle" style="fill:#6D28D9">Y</text>
<rect x="274" y="76" width="24" height="24" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="298" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="346" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="370" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="394" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="274" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="346.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">ALL-BUT-(D₁×D₂) × D₃</text>
<text x="580.0" y="34.0" class="h" text-anchor="middle" style="fill:#0F766E">S</text>
<rect x="508" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="76" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="100" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="124" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="148" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="172" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="532" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="556" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="580" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="604" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="628" y="196" width="24" height="24" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="508" y="76" width="144" height="144" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="580.0" y="246.0" class="t" text-anchor="middle" style="fill:#6B7280">ALL×ALL×D₃</text>
</svg>
</figure>

So <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> and <span data-type="inlineMath" data-latex="S" data-display="no" data-evaluate="no">$S$</span> all get type <span style="font-family: IBM Plex Mono, monospace">(ALL x ALL x D<sub>3</sub>)</span> and Y gets type <span style="font-family: IBM Plex Mono, monospace">(ALL-BUT-(D<sub>1</sub> x D<sub>2</sub>), D<sub>3</sub>)</span>. In this example, that means that either 35 or 36 of 216 steps are now done.

For the third shear, we again need new side wires, and the direction of movement is <span style="font-family: IBM Plex Mono, monospace">(ALL x ALL x something)</span>, so each “step” expands out to <span data-type="inlineMath" data-latex="d²" data-display="no" data-evaluate="no">$d²$</span> (in this example, 36) underlying steps. At the end of the third shear, we get to:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 970 900" width="970" height="900" class="svg-scope-12owqhb">
<title>types_3.svg</title>
<style>.svg-scope-12owqhb text { font-family: Inter, "Segoe UI", "Helvetica Neue", Arial, sans-serif }
.svg-scope-12owqhb .h { font-size: 18px; font-weight: 700 }
.svg-scope-12owqhb .t { font-size: 13px; font-weight: 600 }
.svg-scope-12owqhb .g { font-size: 13px; font-weight: 700 }</style>
<rect width="970" height="900" fill="#FFFFFF"/>
<text x="34.0" y="251.0" class="h" text-anchor="start" style="fill:#1D4ED8">X</text>
<line x1="90" y1="200" x2="206" y2="170" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="180" y1="200" x2="296" y2="170" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="90" y1="290" x2="206" y2="260" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="180" y1="290" x2="296" y2="260" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="206" y1="170" x2="322" y2="140" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="296" y1="170" x2="412" y2="140" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="206" y1="260" x2="322" y2="230" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="296" y1="260" x2="412" y2="230" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="322" y1="140" x2="438" y2="110" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="412" y1="140" x2="528" y2="110" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="322" y1="230" x2="438" y2="200" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="412" y1="230" x2="528" y2="200" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="438" y1="110" x2="554" y2="80" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="528" y1="110" x2="644" y2="80" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="438" y1="200" x2="554" y2="170" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="528" y1="200" x2="644" y2="170" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="554" y1="80" x2="670" y2="50" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="644" y1="80" x2="760" y2="50" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="554" y1="170" x2="670" y2="140" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="644" y1="170" x2="760" y2="140" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<rect x="90" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="230" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="230" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="230" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="230" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="230" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="230" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="245" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="245" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="245" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="245" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="245" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="245" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="260" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="260" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="260" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="260" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="260" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="260" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="275" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="275" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="275" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="275" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="275" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="275" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="200" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="206" y="170" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="170" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="170" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="170" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="170" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="170" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="185" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="185" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="185" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="185" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="185" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="185" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="200" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="200" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="200" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="200" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="200" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="200" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="215" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="215" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="215" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="215" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="215" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="215" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="230" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="230" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="230" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="230" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="230" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="230" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="245" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="245" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="245" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="245" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="245" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="245" width="15" height="15" fill="#4ADE80" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="170" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="322" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="200" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="215" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="140" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="438" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="170" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="185" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="110" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="554" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="140" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="155" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="80" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="670" y="50" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="50" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="50" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="50" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="50" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="50" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="65" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="65" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="65" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="65" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="65" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="65" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="80" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="95" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="110" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="125" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="50" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="782.0" y="100.0" class="t" text-anchor="start" style="fill:#6B7280">ALL</text>
<line x1="291.0" y1="136" x2="251.0" y2="170" stroke="#15803D" stroke-width="1.6"/>
<circle cx="251.0" cy="170" r="3" fill="#15803D"/>
<text x="291.0" y="130.0" class="g" text-anchor="middle" style="fill:#15803D">single step</text>
<text x="34.0" y="541.0" class="h" text-anchor="start" style="fill:#6D28D9">Y</text>
<line x1="90" y1="490" x2="206" y2="460" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="180" y1="490" x2="296" y2="460" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="90" y1="580" x2="206" y2="550" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="180" y1="580" x2="296" y2="550" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="206" y1="460" x2="322" y2="430" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="296" y1="460" x2="412" y2="430" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="206" y1="550" x2="322" y2="520" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="296" y1="550" x2="412" y2="520" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="322" y1="430" x2="438" y2="400" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="412" y1="430" x2="528" y2="400" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="322" y1="520" x2="438" y2="490" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="412" y1="520" x2="528" y2="490" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="438" y1="400" x2="554" y2="370" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="528" y1="400" x2="644" y2="370" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="438" y1="490" x2="554" y2="460" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="528" y1="490" x2="644" y2="460" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="554" y1="370" x2="670" y2="340" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="644" y1="370" x2="760" y2="340" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="554" y1="460" x2="670" y2="430" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="644" y1="460" x2="760" y2="430" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<rect x="90" y="490" width="15" height="15" fill="#FFFFFF" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="550" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="550" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="550" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="550" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="550" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="550" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="565" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="565" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="565" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="565" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="565" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="565" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="490" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="206" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="520" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="535" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="460" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="322" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="490" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="505" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="430" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="438" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="460" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="475" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="400" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="554" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="430" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="445" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="370" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="670" y="340" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="340" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="340" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="340" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="340" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="340" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="355" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="355" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="355" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="355" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="355" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="355" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="370" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="385" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="400" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="415" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="340" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="782.0" y="390.0" class="t" text-anchor="start" style="fill:#6B7280">ALL-BUT-(D₁×D₂×D₃)</text>
<text x="34.0" y="831.0" class="h" text-anchor="start" style="fill:#0F766E">S</text>
<line x1="90" y1="780" x2="206" y2="750" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="180" y1="780" x2="296" y2="750" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="90" y1="870" x2="206" y2="840" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="180" y1="870" x2="296" y2="840" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="206" y1="750" x2="322" y2="720" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="296" y1="750" x2="412" y2="720" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="206" y1="840" x2="322" y2="810" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="296" y1="840" x2="412" y2="810" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="322" y1="720" x2="438" y2="690" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="412" y1="720" x2="528" y2="690" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="322" y1="810" x2="438" y2="780" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="412" y1="810" x2="528" y2="780" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="438" y1="690" x2="554" y2="660" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="528" y1="690" x2="644" y2="660" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="438" y1="780" x2="554" y2="750" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="528" y1="780" x2="644" y2="750" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="554" y1="660" x2="670" y2="630" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="644" y1="660" x2="760" y2="630" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="554" y1="750" x2="670" y2="720" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<line x1="644" y1="750" x2="760" y2="720" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>
<rect x="90" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="840" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="840" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="840" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="840" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="840" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="840" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="855" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="105" y="855" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="120" y="855" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="135" y="855" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="150" y="855" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="165" y="855" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="90" y="780" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="206" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="810" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="221" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="236" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="251" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="266" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="281" y="825" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="206" y="750" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="322" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="780" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="337" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="352" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="367" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="382" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="397" y="795" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="322" y="720" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="438" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="750" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="453" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="468" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="483" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="498" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="513" y="765" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="438" y="690" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="554" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="720" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="569" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="584" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="599" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="614" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="629" y="735" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="554" y="660" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<rect x="670" y="630" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="630" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="630" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="630" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="630" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="630" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="645" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="645" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="645" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="645" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="645" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="645" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="660" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="675" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="690" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="685" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="700" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="715" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="730" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="745" y="705" width="15" height="15" fill="#C4B5FD" stroke="#D1D5DB" stroke-width="1"/>
<rect x="670" y="630" width="90" height="90" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>
<text x="782.0" y="680.0" class="t" text-anchor="start" style="fill:#6B7280">ALL</text>
</svg>
</figure>

So <span data-type="inlineMath" data-latex="X" data-display="no" data-evaluate="no">$X$</span> and <span data-type="inlineMath" data-latex="S" data-display="no" data-evaluate="no">$S$</span> get type <span style="font-family: IBM Plex Mono, monospace">(ALL, ALL, ALL)</span> and <span data-type="inlineMath" data-latex="Y" data-display="no" data-evaluate="no">$Y$</span> gets type <span style="font-family: IBM Plex Mono, monospace">(ALL-BUT-(D<sub>1</sub> x D<sub>2</sub> x D<sub>3</sub>))</span>. And we’re done.

Second, the base building block of this whole mechanism was so far a <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> matrix operating over two dimensions. To get asymptotic gains, we still need to recurse it. To do that, we replace “dimension” with “bucket of dimensions”, and “<span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span>” with “Walsh”.

Now, let’s look at the asymptotics. We came in doing Walshes on a cube containing <span data-type="inlineMath" data-latex="O(d^9)" data-display="no" data-evaluate="no">$O(d^9)$</span> <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pairs, and pair had lots of side wires, bringing the total to <span data-type="inlineMath" data-latex="O(d^{12})" data-display="no" data-evaluate="no">$O(d^{12})$</span> wires. This would “normally” take <span data-type="inlineMath" data-latex="O(d^{15})" data-display="no" data-evaluate="no">$O(d^{15})$</span> steps (remember, the total path now has <span data-type="inlineMath" data-latex="d³" data-display="no" data-evaluate="no">$d³$</span> steps because of the tensoring we just described). But here, we shaved off a single step from each <span data-type="inlineMath" data-latex="(X, Y)" data-display="no" data-evaluate="no">$(X, Y)$</span> pair, so we got it done in <span data-type="inlineMath" data-latex="O(d^{15}) - O(d^9)" data-display="no" data-evaluate="no">$O(d^{15}) - O(d^9)$</span> steps, plus linear work. Once you fix a constant for <span data-type="inlineMath" data-latex="d" data-display="no" data-evaluate="no">$d$</span>, this means you can reduce a Walsh batch of size <span data-type="inlineMath" data-latex="k" data-display="no" data-evaluate="no">$k$</span> to <span data-type="inlineMath" data-latex="l &lt; m" data-display="no" data-evaluate="no">$l \lt  m$</span> Walsh batches of size <span data-type="inlineMath" data-latex="\frac{k}{m}" data-display="no" data-evaluate="no">$\frac{k}{m}$</span> plus linear work. Once you recurse this, you can do <span data-type="inlineMath" data-latex="N" data-display="no" data-evaluate="no">$N$</span> walshes in time <span data-type="inlineMath" data-latex="O(N * log(N)^{log_m(l)})" data-display="no" data-evaluate="no">$O(N * log(N)^{log_m(l)})$</span>. In practice, that’s roughly <span data-type="inlineMath" data-latex="O(N * log(N)^{1 - 2^{-182}})" data-display="no" data-evaluate="no">$O(N * log(N)^{1 - 2^{-182}})$</span>.

And we’re done!

## What lessons can we learn from all this?

This is where this post ceases to be a math explainer, and becomes a very opinionated take.

**First of all, the above algorithm is made up of building blocks that have existed for decades**. The idea that if you can break up a super-linear thing into fewer superlinear things than you’re “supposed to” have, plus lots of linear work, then you can get asymptotic speedups, is the fundamental trick behind Karatsuba and Strassen.

**Second, the above algorithm is *complicated***. First, we turned multiplication into an FFT. Then, we built an FFT out of Walshes, by tensoring multiple sub-FFTs together to run them in parallel. Then, we did the pile of Walshes by running them in parallel, putting them into (X, Y) pairs that we pretend have different “types”, and using go-between wires to swap their values during the Walsh. And to avoid going backward along the Walsh transform chain, we represented each value as a combination of side wires and a small number of shared sums. Then, because there are three shears in a swap, we tensored that whole algorithm in a cube. And then we recursed by replacing the inner <span data-type="inlineMath" data-latex="\sqrt{NOT}" data-display="no" data-evaluate="no">$\sqrt{NOT}$</span> with a Walsh.

**Think of algorithm design as being a game where there are a few hundred types of Lego bricks, and if you arrange them together in the right way, you get a useful algorithm. Human math is doing that with the constraint that we humans are only able to keep** [**5-9 objects in our heads at once**](https://en.wikipedia.org/wiki/The_Magical_Number_Seven,_Plus_or_Minus_Two)**. AI math is the same, using the same basic Lego bricks, but keeping 6089 objects in its head at once instead - and being able to make much more complicated constructions to show for it**.

**Third, the greater number of moving parts is exactly where the “galacticness” comes from.** Each step in the tower added its own overhead. We had to use a more-obscure less-concretely-efficient FFT because it’s more amenable to tensoring. We had to _cube inside a cube_, and then add even more side wires _on top of that_. We had to do an ungodly amount of additions, just to avoid a single sub-Walsh along the X and Y. The complexity of the algorithm is both what put it slightly outside our reach to invent before the bots came, _and_ what makes it impractical in real life.

One other place where you can see the same mechanism playing out is [indistinguishability obfuscation protocols](https://vitalik.eth.limo/general/2026/06/29/obfuscation1.html), specifically the more conservative school building from close-to-standard assumptions. There too, the constructions are a tower stacking half of all the cryptographic primitives we invented before on top of each other. And there too, the sheer height of the tower is simultaneously what makes it so hard to understand, _and_ so impractical in terms of concrete runtime.

**Fourth, we get diminishing returns from greater complexity**. For hundreds of years, we have had the <span data-type="inlineMath" data-latex="O(n^2)" data-display="no" data-evaluate="no">$O(n^2)$</span> “schoolbook” multiplication algorithm. For about sixty years, we have had the <span data-type="inlineMath" data-latex="O(n*log(n)^{1+\epsilon})" data-display="no" data-evaluate="no">$O(n*log(n)^{1+\epsilon})$</span> FFT-based multiplication algorithm. And now, [the latest result](https://vitalik.eth.limo/general/2026/07/28/obfuscation_part_ii_diamond_io.html) knocks it down to <span data-type="inlineMath" data-latex="O(n*log(n)^{0.5+\epsilon})" data-display="no" data-evaluate="no">$O(n*log(n)^{0.5+\epsilon})$</span>, with galactic constants. Complexity goes up exponentially, the gains decrease approaching an asymptote. We saw a similar thing with matrix multiplication: first we got naive <span data-type="inlineMath" data-latex="O(n^3)" data-display="no" data-evaluate="no">$O(n^3)$</span> multiplication, then we got <span data-type="inlineMath" data-latex="O(n^{\approx 2.8})" data-display="no" data-evaluate="no">$O(n^{\approx 2.8})$</span> Strassen multiplication, then we got progressively more complicated algorithms dropping the exponent down to <span data-type="inlineMath" data-latex="O(n^{\approx 2.37})" data-display="no" data-evaluate="no">$O(n^{\approx 2.37})$</span>, and this year finally we got an AI-driven leap to <span data-type="inlineMath" data-latex="O(n^{2.25})" data-display="no" data-evaluate="no">$O(n^{2.25})$</span> - but in reality, only Strassen ended up useful, and the later improvements ended up too galactic to matter.

Basically, the jump from “smart high school student” to “2000-era human frontier” seems plausibly more meaningful than the jump from “2000-era human frontier” to “superintelligent god math”.

**Fifth, annoyingly for theoreticians, the asymptotic complexity of many problems quite possibly won’t be a clean function like “n \* log(n)”. It may well look more like an inverse Busy Beaver**: an incomputable infimum over an infinite set of algorithms, with new algorithms that have progressively less-meaningfully better asymptotics and progressively worse constant-factor overhead that can be discovered at greater and greater levels of complexity.

This is a pattern that has already been playing out. There are quite few “elegant” algorithms that have been invented after 2000. Generally, the “elegant” algorithms that computer scientists know and love have already been around for half a century. So far, AI has been “merely” continuing and accelerating this trend. I expect this to continue.

**Now, let’s apply these intuitions to the cryptography breakthrough everyone is talking about at the time of this writing: the potential O(n<sup>1/3</sup>) elliptic curve break**. There, it is very plausible that the break will be “meaningful” and non-galactic. The basic reason is that the asymptotics are exponential and not polynomial, and so it’s much easier for better asymptotics to overcome worse constant factors.

The precedent to look at is what already happened to factoring.

The naive <span data-type="inlineMath" data-latex="O(n^{1/2})" data-display="no" data-evaluate="no">$O(n^{1/2})$</span> factoring algorithm is trial division: given an <span data-type="inlineMath" data-latex="N" data-display="no" data-evaluate="no">$N$</span> that equals some unknown <span data-type="inlineMath" data-latex="p*q" data-display="no" data-evaluate="no">$p*q$</span>, try <span data-type="inlineMath" data-latex="p=2" data-display="no" data-evaluate="no">$p=2$</span>, then <span data-type="inlineMath" data-latex="p=3" data-display="no" data-evaluate="no">$p=3$</span>, then <span data-type="inlineMath" data-latex="p=5" data-display="no" data-evaluate="no">$p=5$</span>, keep going until <span data-type="inlineMath" data-latex="p \ge \sqrt{N}" data-display="no" data-evaluate="no">$p \ge \sqrt{N}$</span>. In the 1970s, we discovered <span data-type="inlineMath" data-latex="O(n^{1/3})" data-display="no" data-evaluate="no">$O(n^{1/3})$</span> algorithms that beat this. The first algorithm to beat it by a wide margin is the quadratic sieve. Here is the quadratic sieve:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 882 248" font-family="JetBrains Mono, IBM Plex Mono, ui-monospace, Menlo, Consolas, monospace" width="882" height="248" class="svg-scope-ta3r3f">
  <style>.svg-scope-ta3r3f text { font-family:inherit }
.svg-scope-ta3r3f .fx { font-family:"STIX Two Text","Cambria Math",Cambria,Georgia,serif; font-style:italic }</style>
  <rect width="882" height="248" fill="#ffffff"/>
  <defs>
    <marker id="mq" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#046b3d"/></marker>
  </defs>
  <text x="4" y="20" fill="#0c2438" font-size="16" font-weight="700">N = 15347</text>
  <text x="140" y="20" fill="#2b3a46" font-size="13.5">factor base { 2, 17, 23, 29, 31, 47 }</text>
  <rect x="0" y="34" width="268" height="140" rx="8" fill="#eef4f9" stroke="#a9c4d8" stroke-width="1.4"/>
  <text x="14" y="56" fill="#2b3a46" font-size="12.5">X</text>
  <text x="62" y="56" fill="#2b3a46" font-size="12.5">(X+124)²−N</text>
  <text x="150" y="56" fill="#2b3a46" font-size="12.5">factors</text>
  <g font-size="15">
    <text x="14" y="80" fill="#0c2438">0</text>
    <text x="62" y="80" fill="#046b3d" font-weight="700">29</text>
    <text x="150" y="80" fill="#114e85">29</text>
    <text x="14" y="102" fill="#0c2438">3</text>
    <text x="62" y="102" fill="#046b3d" font-weight="700">782</text>
    <text x="150" y="102" fill="#114e85">2·17·23</text>
    <text x="14" y="124" fill="#0c2438">71</text>
    <text x="62" y="124" fill="#046b3d" font-weight="700">22678</text>
    <text x="150" y="124" fill="#114e85">2·17·23·29</text>
    <text x="14" y="146" fill="#0c2438">116</text>
    <text x="62" y="146" fill="#046b3d" font-weight="700">42253</text>
    <text x="150" y="146" fill="#114e85">29·31·47</text>
  </g>
  <line x1="276" y1="104" x2="298" y2="104" stroke="#046b3d" stroke-width="2.2" marker-end="url(#mq)"/>
  <text x="287" y="93" text-anchor="middle" fill="#2b3a46" font-size="12">mod 2</text>
  <rect x="308" y="34" width="168" height="140" rx="8" fill="#eef4f9" stroke="#a9c4d8" stroke-width="1.4"/>
  <path d="M336 50 C329 52 327 56 327 62 V146 C327 152 329 156 336 158" fill="none" stroke="#0c2438" stroke-width="2"/>
  <path d="M458 50 C465 52 467 56 467 62 V146 C467 152 465 156 458 158" fill="none" stroke="#0c2438" stroke-width="2"/>
  <g font-size="16" fill="#0c2438" text-anchor="middle">
    <text y="80"><tspan x="342">0</tspan><tspan x="364">0</tspan><tspan x="386">0</tspan><tspan x="408">1</tspan><tspan x="430">0</tspan><tspan x="452">0</tspan></text>
    <text y="102"><tspan x="342">1</tspan><tspan x="364">1</tspan><tspan x="386">1</tspan><tspan x="408">0</tspan><tspan x="430">0</tspan><tspan x="452">0</tspan></text>
    <text y="124"><tspan x="342">1</tspan><tspan x="364">1</tspan><tspan x="386">1</tspan><tspan x="408">1</tspan><tspan x="430">0</tspan><tspan x="452">0</tspan></text>
    <text y="146"><tspan x="342">0</tspan><tspan x="364">0</tspan><tspan x="386">0</tspan><tspan x="408">1</tspan><tspan x="430">1</tspan><tspan x="452">1</tspan></text>
  </g>
  <text x="392" y="196" text-anchor="middle" fill="#046b3d" font-size="15" font-weight="700">S = [ 1  1  1  <tspan fill="#8f4300">0</tspan> ]</text>
  <text x="392" y="214" text-anchor="middle" fill="#2b3a46" font-size="11.5">0 = skip this row</text>
  <line x1="480" y1="104" x2="502" y2="104" stroke="#046b3d" stroke-width="2.2" marker-end="url(#mq)"/>
  <text x="491" y="93" text-anchor="middle" fill="#2b3a46" font-size="12">×S</text>
  <rect x="508" y="34" width="344" height="182" rx="8" fill="#eef4f9" stroke="#a9c4d8" stroke-width="1.4"/>
  <g font-size="13.5">
    <text x="514" y="64" fill="#0c2438">29·782·22678 = <tspan fill="#046b3d" font-weight="700">22678²</tspan></text>
    <text x="514" y="90" fill="#0c2438">124²·127²·195² = <tspan fill="#046b3d" font-weight="700">3070860²</tspan></text>
  </g>
  <text x="514" y="120" fill="#0c2438" font-size="12.5" font-weight="700">3070860² − 22678² <tspan fill="#552096">= k·N = k·p·q</tspan></text>
  <g font-size="13.5" fill="#0c2438">
    <text x="514" y="176">gcd(3070860 − 22678, N) =</text>
    <text x="514" y="204">gcd(3070860 + 22678, N) =</text>
  </g>
  <g fill="#046b3d" font-size="15" font-weight="800">
    <text x="735" y="148">15347 =</text>
    <text x="735" y="176">103 ×</text>
    <text x="735" y="204">149</text>
  </g>
</svg>
</figure>

After the quadratic sieve, we came up with something even better, the [general number field sieve (GNFS)](https://en.wikipedia.org/wiki/General_number_field_sieve). The complexity increase from QS to GNFS is large, but the gain is *smaller* than the gain from trial division to QS.

There is a very plausible story to tell, where similar algorithms exist for elliptic curves, perhaps with less favorable (for the attacker) asymptotics, where the complexity of coming up with each algorithm is a few steps higher. It probably won’t look like QS with tower of tweaks to adapt it to elliptic curves - it may be a different set of lego bricks.

So on the whole, we get something like:

<figure data-type="resizable-media" data-align="center">
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="445" viewBox="0 0 880 445" font-family="Helvetica, Arial, sans-serif">
  <rect width="880" height="445" fill="#ffffff"/>
  <line x1="585" y1="20" x2="585" y2="425" stroke="#7f8c8d" stroke-width="2" stroke-dasharray="2,6" stroke-linecap="round"/>
  <g font-size="19" font-weight="bold" fill="#2c3e50">
    <text x="140" y="50">Naive</text>
    <text x="300" y="50">Undergrad</text>
    <text x="460" y="42">Human</text>
    <text x="460" y="64">frontier</text>
    <text x="615" y="50">Soon AI?</text>
    <text x="760" y="38">Super-</text>
    <text x="760" y="60">advanced</text>
    <text x="760" y="82">AI?</text>
  </g>
  <g font-size="21" font-weight="bold" fill="#2c3e50">
    <text x="15" y="180">Factoring</text>
    <text x="15" y="345">Elliptic</text>
    <text x="15" y="369">curves</text>
  </g>
  <g font-size="16" fill="#555555">
    <text x="140" y="155">Trial division</text>
    <text x="300" y="155">Quadratic sieve</text>
    <text x="460" y="155">GNFS</text>
    <text x="615" y="155" fill="#95a5a6" font-style="italic">?</text>
    <text x="760" y="155" fill="#95a5a6" font-style="italic">?</text>
  </g>
  <g font-size="23" fill="#1a5276">
    <text x="140" y="195">~ 2<tspan font-size="14" dy="-10">log n / 2</tspan></text>
    <text x="300" y="195">~ 2<tspan font-size="14" dy="-10">log(n)<tspan font-size="10" dy="-6">1/2</tspan></tspan></text>
    <text x="460" y="195">~ 2<tspan font-size="14" dy="-10">log(n)<tspan font-size="10" dy="-6">1/3</tspan></tspan></text>
    <text x="615" y="195" fill="#95a5a6">~ 2<tspan font-size="14" dy="-10">log(n)<tspan font-size="10" dy="-6">1/5</tspan></tspan><tspan dy="16"> ?</tspan></text>
  </g>
  <g font-size="16" fill="#555555">
    <text x="140" y="330">Trial and error</text>
    <text x="300" y="330">Pollard rho etc</text>
    <text x="760" y="330" fill="#95a5a6" font-style="italic">?</text>
  </g>
  <g fill="#555555">
    <text x="460" y="330" font-size="16">Cheon</text>
    <text x="460" y="352" font-size="13" font-style="italic">shave a few bits</text>
    <text x="460" y="370" font-size="13" font-style="italic">off Pollard rho</text>
    <text x="460" y="388" font-size="13" font-style="italic">when many <tspan font-style="normal">G·s<tspan font-size="10" dy="-4">k</tspan></tspan></text>
    <text x="460" y="406" font-size="13" font-style="italic">are available</text>
  </g>
  <g font-size="23" fill="#1a5276">
    <text x="140" y="370">~ 2<tspan font-size="14" dy="-10">log n</tspan></text>
    <text x="300" y="370">~ 2<tspan font-size="14" dy="-10">log n / 2</tspan></text>
    <text x="615" y="370" fill="#95a5a6">~ 2<tspan font-size="14" dy="-10">log(n)<tspan font-size="10" dy="-6">1/3</tspan></tspan><tspan dy="16"> ?</tspan></text>
  </g>
</svg>
</figure>

Here, these new algorithms _do_ have large constant factors. But the constant factors are small relative to the asymptotics. That said, the further rightward we go, the less meaningful each gain in asymptotics becomes, and on the flip side, the constant factors will probably get exponentially worse.

**This is where I get to my hopeful (for cryptography) prediction**:

* **I believe that P ≠ NP.**
* I believe that few of the cryptographic algorithms we rely on today will get _fully_ broken. Rather, many will get broken _at current parameter settings_.
* **We will have to bump up parameters**, in some cases by a lot, to deal with this, and accept or engineer around the resulting inefficiencies. In some cases, some primitives will die off due to being outcompeted at new safety margins, not due to becoming unsafe at any size (eg. I predict lattice-based signatures will become less concretely efficient than hash-based signatures)
* **We will see diminishing returns from the growing complexity of attacks**. AI will keep getting smarter and smarter and dazzling us with combinations of twenty lego bricks that boggle our minds, but **greater complexity generally introduces (often exponentially) bigger constant factors, and so past some point it becomes self-defeating in the real world**. Even asymptotically, I predict that the gains from going from 5 to 15 lego bricks will be greater than the gains from going from 15 to 1000 lego bricks.
* **At some point, the dust will settle, and we will know much more about how secure which primitives are**. Either we will have proofs (of P ≠ NP and concrete lower bounds on specific problems), or we’ll get to a point where it’s clear that greater complexity only brings marginal diminishing returns.

This is how I see the future of algorithmic progress. I believe we will mostly be discovering bigger combinations of familiar lego bricks. The reactions will be rarely “wow, I was an idiot for not thinking of that” and most often “ok yeah I could have invented that if you gave me drugs to boost my IQ and my motivation to read all prior art from every subfield and let me think about the problem for another 8720 years”. And the results will feel like an acceleration, but still ultimately continuous, with the direction that math has been going so far.