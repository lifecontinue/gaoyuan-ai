# Public contact, writing index and practice onboarding

The About and original study room remove the invalid placeholder email. The public official-account QR code comes from the already-published site asset, and the study room points to the About contact anchor. No private address is added.

The writing directory is immediately visible, including a static fallback index. The existing first-party posts catalog powers live search and category filtering. Deep links and the editorial reader are preserved; the old guide is available at #/assistant. Results and scroll are retained in session storage; no data is sent anywhere.

FRET FLOW presents two opt-in controls, using the existing synth or microphone entry point and preserving the original bundle. The source currently generates canned practice advice even in microphone mode; the page explicitly labels it as an example. No automatic mic access or new endpoints.

Inputs (as fetched from the public production routes) belong in in/: home, essay, essayjs, about, room, practice, posts. Run python build.py and node test.cjs to check the static output and behavior. Practice still uses the original absolute CSS and JS files and no new routes are needed.
