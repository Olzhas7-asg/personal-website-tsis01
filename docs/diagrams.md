# Diagram sources (Mermaid)

## Sequence diagram — language switching
```mermaid
sequenceDiagram
  actor V as Visitor
  participant B as Language button
  participant A as app.js
  participant D as i18n.js (dictionary)
  participant S as localStorage / URL
  V->>B: click KK
  B->>A: apply("kk")
  A->>D: read texts for "kk"
  D-->>A: entries
  A->>A: set textContent, html lang, title, aria-pressed
  A->>S: save lang, set ?lang=kk
  A-->>V: page shown in Kazakh
```

## Use case diagram
```mermaid
flowchart LR
  V((Visitor)) --> U1[Read about the student]
  V --> U2[Switch language KK/RU/EN]
  V --> U3[Browse education and portfolio]
  V --> U4[Send message via validated form]
  O((Owner)) --> U5[Edit text in i18n.js]
  O --> U6[Run tests and deploy to InfinityFree]
```

## Component diagram
```mermaid
flowchart TD
  HTML[HTML pages] --> CSS[css/style.css]
  HTML --> APP[js/app.js]
  HTML --> I18N[js/i18n.js]
  APP -->|reads| I18N
  APP -->|stores language| LS[(localStorage)]
```
