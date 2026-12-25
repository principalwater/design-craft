# Liquid Glass & Apple Documentation Reference

> Proprietary Apple documentation is summarized here for engineering reference only; consult the official URLs or local Xcode installation for authoritative API details.

## Official Online References

- Layout: `https://developer.apple.com/design/human-interface-guidelines/layout`
- Materials (Liquid Glass): `https://developer.apple.com/design/human-interface-guidelines/materials`
- Motion: `https://developer.apple.com/design/human-interface-guidelines/motion`
- Typography: `https://developer.apple.com/design/human-interface-guidelines/typography`
- Color: `https://developer.apple.com/design/human-interface-guidelines/color`
- Accessibility: `https://developer.apple.com/design/human-interface-guidelines/accessibility`
- Apple Design Overview: `https://developer.apple.com/design/`

Note: Apple HIG pages expose official Markdown alternates via `<link rel="alternate" type="text/markdown">` (appending `.md` to the HIG URL).

## Local Xcode Bundled Documentation

When Xcode is installed on macOS, consult:
`/Applications/Xcode.app/Contents/PlugIns/IDEIntelligenceChat.framework/Versions/A/Resources/AdditionalDocumentation/`

Key guides for UI, materials, and visualization:
- `SwiftUI-Implementing-Liquid-Glass-Design.md`
- `AppKit-Implementing-Liquid-Glass-Design.md`
- `UIKit-Implementing-Liquid-Glass-Design.md`
- `WidgetKit-Implementing-Liquid-Glass-Design.md`
- `SwiftUI-New-Toolbar-Features.md`
- `Swift-Charts-3D-Visualization.md`

## Web / PWA Approximation of Liquid Glass Chrome

Apply only to floating chrome (top bar, bottom tab bar, floating sheet header):

```css
.chrome-glass {
  background: var(--glass-bg);
  backdrop-filter: saturate(160%) blur(var(--glass-blur));
  -webkit-backdrop-filter: saturate(160%) blur(var(--glass-blur));
  border-color: var(--glass-border);
}

@media (prefers-reduced-transparency: reduce) {
  .chrome-glass {
    background: var(--surface);
    backdrop-filter: none;
    -webkit-backdrop-filter: none;
  }
}
```

Checklist:
- [ ] Content panels, tables, and editors use opaque `--surface` (never blurred glass).
- [ ] Scrolling content beneath glass chrome maintains legible control contrast in both Light and Dark themes.
- [ ] Safe-area insets (`env(safe-area-inset-top|bottom|left|right)`) pad chrome edges without shrinking touch targets below 44px.
- [ ] `apple-mobile-web-app-capable`, `apple-touch-icon` (180×180), and theme-matched `theme-color` meta tags set for installed PWAs.
