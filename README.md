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


## Available in 10 Languages / 10 Dilde Mevcut

| Language | Live Site |
|----------|-----------|
| English | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| Türkçe | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| العربية | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| Español | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| Português | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| Русский | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| 中文 | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| Deutsch | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| Français | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |
| 日本語 | [https://mustafa-soylu-full-stack-developer.github.io/syldamga/](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |

The site auto-detects your browser language. Click the language selector to switch manually.

---

**Türkçe:** Site tarayıcı dilinizi otomatik algılar. Dil değiştirici ile manuel olarak değiştirebilirsiniz.

**العربية:** يكتشف الموقع لغة متصفحك تلقائيًا. استخدم محدد اللغة للتغيير يدويًا.

**Español:** El sitio detecta automáticamente el idioma de tu navegador.

**Português:** O site detecta automaticamente o idioma do seu navegador.

**Русский:** Сайт автоматически определяет язык браузера.

**中文:** 网站自动检测您的浏览器语言。

**Deutsch:** Die Website erkennt Ihre Browsersprache automatisch.

**Français:** Le site détecte automatiquement la langue de votre navigateur.

**日本語:** サイトはブラウザの言語を自動的に検出します。

## Contribute

This project is open to contributions — improvements, translations, corrections, and new ideas are welcome.

**How it works:**

1. Open a contribution proposal via GitHub Issues:
   [Submit a proposal](https://github.com/mustafa-soylu-full-stack-developer/syldamga/issues/new?labels=contribution&title=%5BCONTRIBUTION%5D+&template=contribution.md&assignees=mustafa-soylu-full-stack-developer)
2. Describe your idea clearly — what, why, and how
3. We review and respond
4. If approved, you can open a pull request

All proposals are reviewed by **Mustafa SOYLU** before any changes go live.

> This project is built for humanity. Quality and accuracy matter more than speed.
