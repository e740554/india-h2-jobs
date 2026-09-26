# Direct hosting on hygoat.in

Date: 2026-09-25. Recommendation: serve a tagged static Atlas release at `https://hygoat.in/workforce-atlas/` while retaining the public `india-h2-jobs` repository as its source.

## What the checkout shows

The website checkout is `C:\Users\74055\OneDrive\Documents\GitHub\hygoat_web`. `next.config.js` uses static export. Netlify publishes `out`. There is no existing application route for the Atlas.

`public/_redirects:26-27` contains forced rules redirecting `/workforce-atlas` and its children to `/`. These rules override a static Atlas directory. [Netlify documents this forced-redirect behavior](https://docs.netlify.com/manage/routing/redirects/redirect-options/#force-redirects).

Verified-TLS requests could not confirm the current deployed route. Windows requests returned `SEC_E_NO_CREDENTIALS`; web retrieval also failed. The redirect finding above is checkout evidence, not a claim about the current deployment.

## Minimal integration

1. Finish the Atlas release, update its version and citation together, and create a clean tag.
2. Build that tag with `python build/build.py --base-url /workforce-atlas`.
3. Copy the complete generated publish tree into the website's `public/workforce-atlas/`. Include nested pages, CSS, JavaScript, fonts, vendor assets, JSON, CSV, and `.nojekyll`. Exclude research notes and development evidence.
4. Include the same-tag MIT `LICENSE`, `CITATION.cff`, and a small manifest recording upstream repository, tag, commit, and build command.
5. Remove only the two forced `/workforce-atlas` rules. Preserve the separate `/atlas` rules unless their behavior is deliberately changed.
6. Add an Atlas link in the existing website navigation. A full-page route is preferable to an iframe for readable controls, keyboard access, and exports.
7. Build the website and verify the Atlas root, methodology, about page, maritime query, assets, mobile layout, CSV downloads, and PDF printing under the final URL.
8. Present the verified website artifact for the founder's production-deploy decision.

The website does not need a new Next.js app route, a reverse proxy, or a frontend framework migration. [Next.js documents public static assets](https://nextjs.org/docs/13/app/building-your-application/optimizing/static-assets) and [static export hosting](https://nextjs.org/docs/14/pages/building-your-application/deploying/static-exports).

## Open-source continuity

Keep source, issues, build instructions, releases, and change history public at [india-h2-jobs](https://github.com/e740554/india-h2-jobs). Route improvements back to that repository. Avoid a separate private copy of the Atlas source.

The Atlas has an MIT license. Hosting it on a commercial brand's website does not remove that license. Preserve its copyright and permission notices in distributed copies. The [MIT license summary and text](https://choosealicense.com/licenses/mit/) explain these conditions. Third-party data and font notices retain their own terms.

Keep the visible GitHub and methodology links, the dataset version, and citation metadata. Website hosting and public source ownership are separate choices. The broader HyGOAT website need not adopt the Atlas license merely to host its generated release.

This session did not edit or deploy `hygoat_web`. Do not publish the current dirty Atlas working tree as if it were the existing `v1.4.5.0` tag.
