# SEACIDE. — Engineering portfolio prototype

A zero-dependency HTML/CSS/JS portfolio with conceptual 3D hardware previews, repository filtering, authorship labels, and optional Rust/WASM camera projection. No account or credentials are required for the local preview.

## Preview
Open `index.html` in a modern browser. The JS engine works immediately. To serve via HTTP: `python -m http.server 8000`, then open `http://localhost:8000`. Public GitHub loading requires internet access and GitHub API availability.

## Publish to GitHub Pages
1. Create a GitHub repository (e.g. `<username>.github.io` for a user site). Keep it private until you are ready to publish; Pages visibility is not necessarily the same as repository visibility.
2. Upload the **contents** of this folder, including `.github/workflows/pages.yml`, to the `main` branch. The site is already configured for Seacide. Replace the sample entries in `demo` and the about section with verified project information as desired.
3. Go to Settings → Pages → Build and deployment → Source → GitHub Actions. Run the workflow from Actions if it did not start automatically. The workflow tests Rust, compiles the WASM engine, and deploys `index.html` and `engine.wasm`.
4. The deployed URL appears under Settings → Pages. A user site normally uses `https://<username>.github.io/`; a project site normally uses `https://<username>.github.io/<repository>/`.

No deployment was performed during prototype creation. Do not include private repositories, credentials, unreleased schematics or other sensitive material in a public site.

## Local Rust build (optional)
Install Rust using rustup, then:
```sh
rustup target add wasm32-unknown-unknown
cargo test --manifest-path engine/Cargo.toml
cargo build --release --target wasm32-unknown-unknown --manifest-path engine/Cargo.toml
cp engine/target/wasm32-unknown-unknown/release/seacide_engine.wasm engine.wasm
python -m http.server 8000
```
Open the local HTTP URL; the viewer reports `RUST / WASM ACTIVE` when the compiled engine is loaded. Rust was not available in the prototype creation environment, so the supplied build and tests require verification on GitHub Actions or a Rust-enabled machine. JS fallback is intentional. Canvas renders the geometry; Rust computes orthographic projection/depth, not the entire rendering pipeline.

## Customize project data
`demo` is an inline JS array to keep direct-file preview usable; `models` contains conceptual millimetre-scale geometry, not KiCad or STEP assets. A future production version can add a data JSON file and genuine KiCad-exported GLB or STEP-derived meshes; no real ECAD import is included here. The sample ESP32 boards are conceptual, not DRC-verified, and product dimensions are illustrative. Replace handmade/AI placeholder entries with actual code provenance and validation notes.

Public GitHub repositories are fetched client-side, up to the first 100, most recently updated first. Add repository topics `hardware`, `firmware`, `product`, `handmade`, or `ai-assisted` for categorization. Repositories lacking explicit authorship topics are marked unspecified. No private access or tokens are used. GitHub rate limits may apply.

Season selector uses Northern Hemisphere calendar seasons, supports manual overrides and Off, and respects reduced motion. The site uses no external fonts, libraries or images.
