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
<img data-block-id="26c5a4b8-9aad-4ae3-8bd7-2d36709fdcb2" src="data:image/png;base64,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YPGCopMpoWoTCH01V0bdK4juM6Pubaw54vu6eGmoUYf7Nd+Vafd24yLx7iT3Cq9pPRgFXMNiXRn9uKUa34hnRjuIq6KlQgKzFV8djYn/mFaLr+u14mrojuKZ0BE5RZRQDfeK15Iool5JhXCe+8xopfiopbpmR3zeldoCslyxEK+ML2u3VoZ5kMCWCLjPjK5sEreeif3qiqHKwxXf9mJ/lovbcV0Z5kECWyQgroq6t+k6jYsg/p9aUNECIcA9xO24w8UzoXq+/VQtkMxdzZW4evH4TbP4mil+jjbqcH0jNy+CduIudz4TalR0vhfrPjO6IN4ohDCGmJBTlUeOuPJZIgS4V1Y+nwlVCT6gtSiiAYHltCRAAiRAAiRAAiRAAiRAAiRAAq0ToIhyZ5AACZAACZAACZAACZAACZAACSglQBFVipuLkQAJkAAJkAAJkAAJkAAJkAAJUES5B0iABEiABEiABEiABEiABEiABJQSoIgqxc3FSIAESIAESIAESIAESIAESIAEKKLcAyRAAiRAAiRAAiRAAiRAAiRAAkoJUESV4uZiJEACJEACJEACJEACJEACJEACFFHuARIgARIgARIgARIgARIgARIgAaUEKKJKcXMxEiABEiABEiABEiABEiABEiABiij3AAmQAAmQAAmQAAmQAAmQAAmQgFICFFGluLkYCZAACZAACZAACZAACZAACZAARZR7gARIgARIgARIgARIgARIgARIQCkBiqhS3FyMBEiABEiABEiABEiABEiABEiAIso9QAIkQAIkQAIkQAIkQAIkQAIkoJQARVQpbi5GAiRAAiRAAiRAAiRAAiRAAiRAEeUeIAESIAESIAESIAESIAESIAESUEqAIqoUNxcjARIgARIgARIgARIgARIgARKgiHIPkAAJkAAJkAAJkAAJkAAJkAAJKCVAEVWKm4uRAAmQAAmQAAmQAAmQAAmQAAlQRLkHSIAESIAESIAESIAESIAESIAElBKgiCrFrX6xzz//HBUVK1BeXo5ddtlVfQFckQQ8EOA+9QCJpygj4MTjqH/rLTjNzSgYORJZJSXr165/800kGhs3qyV/552R3bWrshq5EAlsiQC/nnJv6EggFovh9dentVraXnuNQvv27XUsmzUFTMBIEZ23YDEWL1mObbp3QVY0igWLlmCHQduitKQIn372FRzHwfBdhwSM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" media-type="secure-img" ipfshash="QmXiuMwEzZsRXPPACVH8WQxa6JtvttWEqGd27XucqSEGZP" mimetype="image/png" encryptionkey="PXg8peZbG2wGHD4EwqnBSG86Jv72595+suVLEQNzNpk=" ipfsurl="https://images.fileverse.io/ipfs/QmXiuMwEzZsRXPPACVH8WQxa6JtvttWEqGd27XucqSEGZP" nonce="5ckfoAScj7IApUrQ" version="2" authtag="elNpZ9Ejy5DU0cBkjeQZ7A==" />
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