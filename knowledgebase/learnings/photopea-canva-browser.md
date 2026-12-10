# Photopea & Canva via browser (chrome-scratch)

Setup: 2026-11-17. Driven visibly through the `chrome-scratch` MCP so the user can watch.
Skills: `/edit-in-photopea`, `/edit-in-canva`.

Add quirks here as they are discovered (login behaviour, file dialogs, download paths, flaky steps).

## Photopea (tested 2026-11-17: removed stud earrings from a portrait)
- `chrome-scratch` `click` needs a snapshot uid, and `upload_file` only accepts paths inside the workspace roots
  (copy the file into the scratchpad first). Photopea's "Open From Computer" doesn't open a file chooser for it.
- **Open a file:** serve its folder with a tiny local HTTP server that sends `Access-Control-Allow-Origin: *`
  (127.0.0.1:8765), then load `https://www.photopea.com#{"files":["http://127.0.0.1:8765/<name>"]}` and **reload**
  (a hash-only navigation doesn't re-read it). Chrome shows a "local network access" prompt — the user must click Allow.
  Stop the server afterwards by PID on that port only (never `taskkill /IM python.exe`).
- The editor is canvas-based: drive it with `evaluate_script`, dispatching pointer+mouse events on the main canvas
  (the one ~1251px wide) at screen coordinates. Worked for Spot Healing Brush clicks. `app` scripting isn't exposed on the top page.
- Menus are DOM: find by text and dispatch pointer/mouse/click events. File → Export as → JPG → set name/quality → Save.
- Exports land in `~/Downloads`. Duplicate the layer (Ctrl+J) before retouching so the original is untouched.
- **Retouching skin: use Clone Stamp (S), not Spot Healing** — Spot Healing smooths the area and loses skin texture.
  Clone Stamp copies real nearby skin. Set the source with a synthetic **K** keydown → click on the source → K keyup
  (an `altKey` flag on the mouse event is NOT enough). With Aligned off, one click on the target stamps the source patch.
  Pick source skin just above the lobe; touch up leftover specks with one more clone. Undo with Ctrl+Z.
- **Tiny objects (<~15 px) on a low-res photo: skip mouse-driven brushes entirely.** Brushes were bigger than the whole earlobe
  (lobe ≈16×16 px, plug ≈8×10 px), so every brush method smeared or reshaped it. What worked (v6): inspect a gridded 14× nearest-neighbour
  crop to see real pixels → build a mask of only the dark plug pixels (+1px halo, never the lobe rim/background) → check the mask
  as an overlay → diffusion-fill the masked pixels from the surrounding skin → add matching fine grain → 1px feather. Pure PIL, no
  numpy needed. Verify only mask pixels changed (diff bbox). Lesson: when a result looks "erased", measure the object's pixel size first.
- Healing Brush (below) was the best *in-Photopea* method but still blurred a lobe this small.
- **In-Photopea method for small things on skin (larger objects):** Healing Brush (not Spot Healing, not colour patches).** Open the tool group by
  dispatching a `contextmenu` on the toolbar icon (20,271) → "Healing Brush Tool". Set source with synthetic K-down → click real
  skin beside the object (cheek next to the lobe) → K-up, then one click on the object with a brush a little bigger than it.
  It copies real skin grain AND blends tone to the surroundings. Do a 2nd pass with a slightly larger brush (`]` x2) to heal the
  faint dark halo. Flat colour patches (even with noise + Hue/Sat) always stayed visible; plain Clone Stamp with a big brush reshaped the lobe.
- Colour-patch method (kept for reference — rejected by the user as too noticeable): new empty layer (Ctrl+Shift+N) → Eyedropper (`i`,
  Source = All Layers) on the pink skin right beside the object → Brush (`b`), size just over the object (`[` / `]`), one dab →
  Filter → Noise → Add Noise (~4%, monochromatic) → Ctrl+U Hue/Sat (about Sat +35, Light −7) to match tone. Because only the patch
  pixels exist on that layer, the noise/adjustment never touches the rest of the photo. A single sampled pixel or the ring
  average came out too grey/pale — sample beside the object, then check tone by reading a screenshot crop with PIL.
- Tool shortcuts need real `press_key` calls (synthetic keydown events for `i` were ignored and the brush painted instead).
  Display canvas is WebGL, so read pixels from a `take_screenshot` file, not `getImageData`.
- Scroll the canvas with a synthetic `wheel` event (deltaY -700 moved ~one screen up at 400% zoom). Ctrl+0 = fit to screen.
- Zoom with Ctrl+= (two steps put both ears on screen). Default Spot Healing brush (~30px) suits stud earrings.
