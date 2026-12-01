# syldamga — Visual Identity Engine

> PNG Stamps · QR Identity · dHash Camera Matching · Python · MIT

Visual identity prototype with decorative PNG/QR generation and perceptual hash matching.

## Live Site

**[mustafa-soylu-full-stack-developer.github.io/syldamga](https://mustafa-soylu-full-stack-developer.github.io/syldamga/)**

## Features

| Feature | Description |
|---------|-------------|
| QR Generator | Canvas-based QR code generator — works in browser, no server |
| Decorative Frames | Kilim / Göktürk / Minimal geometric frame patterns around QR |
| dHash Demo | Upload 2 images → see 64-bit hashes + Hamming distance |
| Offline | 100% offline PWA |

## dHash Algorithm

```
Image → Resize 9×8 grayscale → Compare adjacent pixels → 64-bit hash → Hamming distance
```

| Distance | Meaning |
|----------|---------|
| 0 | Identical |
| 1-5 | Very similar |
| 6-10 | Possibly same subject |
| 11+ | Different |

## Developer

**Mustafa SOYLU**
[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black?style=flat&logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)
[![X](https://img.shields.io/badge/X-mustafasoylu-000?style=flat&logo=x)](https://x.com/mustafasoylu)

> Technology should serve people, not exploit them. Free forever.
