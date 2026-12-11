# Third-Party Licenses and Attribution

`webcraft-agent` bundles and integrates skills from nine upstream open-source repositories. Original plugin orchestration, routing configuration, hooks, and documentation in this repository are licensed under the [MIT License](LICENSE). All upstream skills retain their original licenses and copyright notices below.

## Pinned Upstream Inventory

| Upstream Repository | License | Pinned Commit | Bundled Skills | Integration Mode |
| --- | --- | --- | --- | --- |
| [jsmastery-pro/skills](https://github.com/jsmastery-pro/skills) | MIT | `43b69e44c9ca905fe3a3418ccdf4102255e20d40` | `scope`, `audit`, `architect`, `develop`, `check`, `test`, `document`, `sync`, `debug` | Verbatim (`skills/<name>/`) |
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) | MIT | `afa8da942115f2961fdbfa80807ea0b232ff6c00` | `accessibility`, `best-practices`, `core-web-vitals`, `performance`, `seo`, `web-quality-audit` | Verbatim (`skills/<name>/`) |
| [codewithowais/senior-backend-dev](https://github.com/codewithowais/senior-backend-dev) | MIT | `f6c882d7c4dfeac7edd71d0bd285b3eec039da06` | `senior-backend-dev` | Verbatim (`skills/senior-backend-dev/`) |
| [EvoLinkAI/Awesome-Nano-Banana-3-usecases-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library) | Apache-2.0 | `4546ab2d057b3808912f140805301973844bd5a5` | `nano-banana-parallax`, `nano-banana-live2d` | Adapted (`skills/nano-banana-*/`, zero-key built-in `image-generator` default + optional EvoLink) |
| [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | MIT | `000650b156983f5159695b441477f4e63b25dc85` | `no-ai-slop` | Verbatim (`skills/no-ai-slop/`) |
| [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | MIT | `8da1f030185bdfe8471220585162991eaeb970e9` | `stop-slop` | Verbatim (`skills/stop-slop/`) |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | Apache-2.0 | `4c82bfcadc904d2b90a86e257a03edfc44a18b37` | `remove-ai-watermarks` | Verbatim (`skills/remove-ai-watermarks/`) |
| [Liber1917/skill-router](https://github.com/Liber1917/skill-router) | MIT (per README) | `e10e884d3c7b9652ab7029f6f384f7d1fe9d613c` | `skill-router` | Adapted English autonomous two-tier router (`skills/skill-router/`) |
| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | MIT, © 2026 Jake Van Clief | `8bc2f5610d3843b3ffa31a142effe6b6337fef3c` | `icm-architect` | Verbatim, including the [original license](skills/icm-architect/LICENSE) |

---

## 1. `jsmastery-pro/skills` — MIT License

```text
MIT License

Copyright (c) 2026 JavaScript Mastery

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 8. `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library` — Apache License 2.0 & Third-Party Notices

Source repository: <https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library> (Apache License, Version 2.0, <https://www.apache.org/licenses/LICENSE-2.0>).

Required attribution & notices preserved:
- **`skills/nano-banana-parallax`**: Copyright 2026 Google LLC (original `nano-banana-parallax` skill from `https://github.com/google-gemini/demolab` commit `482f4ef`, Apache-2.0), adapted by EvoLink (`EVOLINK_API_KEY` / EvoLink MCP), and further adapted in `webcraft-agent` (`backdrop_key.mjs` + `clean-rgba --key-bg auto` + `SKILL.md`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Not an official Google product. See `skills/nano-banana-parallax/LICENSE` and `skills/nano-banana-parallax/NOTICE`.
- **`skills/nano-banana-live2d`**: Author `cheercheung`, Apache License 2.0 (`gemini-nano-banana-3` via EvoLink), adapted in `webcraft-agent` (`live2d_pipeline.mjs manifest` / `uncrop` + `SKILL.md` + `NOTICE`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Produces Live2D-style zero-dependency WebGL HTML avatars and is not affiliated with Live2D Inc.

---

## 2. `petergyang/no-ai-slop` — MIT License

```text
MIT License

Copyright (c) 2026 Peter Yang

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 8. `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library` — Apache License 2.0 & Third-Party Notices

Source repository: <https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library> (Apache License, Version 2.0, <https://www.apache.org/licenses/LICENSE-2.0>).

Required attribution & notices preserved:
- **`skills/nano-banana-parallax`**: Copyright 2026 Google LLC (original `nano-banana-parallax` skill from `https://github.com/google-gemini/demolab` commit `482f4ef`, Apache-2.0), adapted by EvoLink (`EVOLINK_API_KEY` / EvoLink MCP), and further adapted in `webcraft-agent` (`backdrop_key.mjs` + `clean-rgba --key-bg auto` + `SKILL.md`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Not an official Google product. See `skills/nano-banana-parallax/LICENSE` and `skills/nano-banana-parallax/NOTICE`.
- **`skills/nano-banana-live2d`**: Author `cheercheung`, Apache License 2.0 (`gemini-nano-banana-3` via EvoLink), adapted in `webcraft-agent` (`live2d_pipeline.mjs manifest` / `uncrop` + `SKILL.md` + `NOTICE`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Produces Live2D-style zero-dependency WebGL HTML avatars and is not affiliated with Live2D Inc.

---

## 3. `hardikpandya/stop-slop` — MIT License

```text
MIT License

Copyright (c) 2025 Hardik Pandya

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 8. `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library` — Apache License 2.0 & Third-Party Notices

Source repository: <https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library> (Apache License, Version 2.0, <https://www.apache.org/licenses/LICENSE-2.0>).

Required attribution & notices preserved:
- **`skills/nano-banana-parallax`**: Copyright 2026 Google LLC (original `nano-banana-parallax` skill from `https://github.com/google-gemini/demolab` commit `482f4ef`, Apache-2.0), adapted by EvoLink (`EVOLINK_API_KEY` / EvoLink MCP), and further adapted in `webcraft-agent` (`backdrop_key.mjs` + `clean-rgba --key-bg auto` + `SKILL.md`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Not an official Google product. See `skills/nano-banana-parallax/LICENSE` and `skills/nano-banana-parallax/NOTICE`.
- **`skills/nano-banana-live2d`**: Author `cheercheung`, Apache License 2.0 (`gemini-nano-banana-3` via EvoLink), adapted in `webcraft-agent` (`live2d_pipeline.mjs manifest` / `uncrop` + `SKILL.md` + `NOTICE`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Produces Live2D-style zero-dependency WebGL HTML avatars and is not affiliated with Live2D Inc.

---

## 4. `wiltodelta/remove-ai-watermarks` — Apache License 2.0

Copyright (c) Victor Kuznetsov (`wiltodelta`). Licensed under the Apache License, Version 2.0 (January 2004). Full license text: <https://www.apache.org/licenses/LICENSE-2.0>.

Notice for `webcraft-agent` users:
- Only the `skills/remove-ai-watermarks/` skill files (`SKILL.md`, `references/`, `scripts/probe.py`) are vendored here.
- The `remove-ai-watermarks` Python CLI is installed independently from PyPI (`uv tool install "remove-ai-watermarks[visible]"`).
- Users must comply with the upstream project's lawful-use scope: clean only user-owned or user-generated assets, never third-party paid/stock watermarks.

---

## 5. `Liber1917/skill-router` — Attribution & Adaptations

Source repository: <https://github.com/Liber1917/skill-router> (declared MIT License in upstream `README.md`, no standalone `LICENSE` file in upstream tree at commit `e10e884d3c7b9652ab7029f6f384f7d1fe9d613c`).

Adaptations made in `skills/skill-router/SKILL.md` (documented in `skills/skill-router/UPSTREAM.md`):
- Translated routing specification from bilingual Chinese/English to English-only.
- Added Two-Tier Scan & Priority rules (Tier 1 bundled `webcraft-agent` core skills prioritized over Tier 2 local specialist skills).
- Changed Load Guard from ask-before-every-skill confirmation to autonomous loading on high-confidence matches (`>= 0.85` or direct build-phase match), pausing only on genuine ambiguity or load-bearing `/architect` decisions.
- Integrated dynamic JSMastery depth routing (`Alpha` vs `Beta`/`GA` vs `Debug` vs `Existing-URL Audit/Upgrade`) and mandatory `stop-slop` -> `no-ai-slop` + `remove-ai-watermarks` exit gates.
- Preserved the core `ENTRY GUARD -> SCAN -> MATCH -> LOAD GUARD -> EXECUTE -> VERIFY -> CONTROL BOUNDARY GUARD` architecture and the `[skill-router]` grep-able audit prefix contract.

---

## 6. `addyosmani/web-quality-skills` — MIT License

```text
MIT License

Copyright (c) 2026 Addy Osmani

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 8. `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library` — Apache License 2.0 & Third-Party Notices

Source repository: <https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library> (Apache License, Version 2.0, <https://www.apache.org/licenses/LICENSE-2.0>).

Required attribution & notices preserved:
- **`skills/nano-banana-parallax`**: Copyright 2026 Google LLC (original `nano-banana-parallax` skill from `https://github.com/google-gemini/demolab` commit `482f4ef`, Apache-2.0), adapted by EvoLink (`EVOLINK_API_KEY` / EvoLink MCP), and further adapted in `webcraft-agent` (`backdrop_key.mjs` + `clean-rgba --key-bg auto` + `SKILL.md`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Not an official Google product. See `skills/nano-banana-parallax/LICENSE` and `skills/nano-banana-parallax/NOTICE`.
- **`skills/nano-banana-live2d`**: Author `cheercheung`, Apache License 2.0 (`gemini-nano-banana-3` via EvoLink), adapted in `webcraft-agent` (`live2d_pipeline.mjs manifest` / `uncrop` + `SKILL.md` + `NOTICE`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Produces Live2D-style zero-dependency WebGL HTML avatars and is not affiliated with Live2D Inc.

---

## 7. `codewithowais/senior-backend-dev` — MIT License

```text
MIT License

Copyright (c) 2026 senior-backend-dev contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 8. `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library` — Apache License 2.0 & Third-Party Notices

Source repository: <https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library> (Apache License, Version 2.0, <https://www.apache.org/licenses/LICENSE-2.0>).

Required attribution & notices preserved:
- **`skills/nano-banana-parallax`**: Copyright 2026 Google LLC (original `nano-banana-parallax` skill from `https://github.com/google-gemini/demolab` commit `482f4ef`, Apache-2.0), adapted by EvoLink (`EVOLINK_API_KEY` / EvoLink MCP), and further adapted in `webcraft-agent` (`backdrop_key.mjs` + `clean-rgba --key-bg auto` + `SKILL.md`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Not an official Google product. See `skills/nano-banana-parallax/LICENSE` and `skills/nano-banana-parallax/NOTICE`.
- **`skills/nano-banana-live2d`**: Author `cheercheung`, Apache License 2.0 (`gemini-nano-banana-3` via EvoLink), adapted in `webcraft-agent` (`live2d_pipeline.mjs manifest` / `uncrop` + `SKILL.md` + `NOTICE`) to support Antigravity's built-in `image-generator` subagent with zero API key by default. Produces Live2D-style zero-dependency WebGL HTML avatars and is not affiliated with Live2D Inc.
