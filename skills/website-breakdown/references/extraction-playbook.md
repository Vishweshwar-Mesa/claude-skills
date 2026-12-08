# Extraction playbook

Run these through a browser JS tool on the site's own origin. The shell often cannot reach arbitrary sites.

## 1. Stack fingerprint
```js
JSON.stringify({
  scripts:[...document.scripts].map(s=>s.src).filter(Boolean),
  css:[...document.querySelectorAll('link[rel=stylesheet]')].map(l=>l.href),
  globals:['gsap','ScrollTrigger','Lenis','THREE','PIXI','Swiper','barba','lottie','Webflow','__NEXT_DATA__','Alpine'].filter(k=>k in window),
  generator:document.querySelector('meta[name=generator]')?.content
})
```

## 2. Read a source file in slices
```js
(await fetch(URL).then(r=>r.text())).slice(0,17000)   // then 17000, 34000, ...
```
Minified code is fine: look for strings, numbers, and known API names.

## 3. Pull CSS facts
```js
const css=await fetch(CSS_URL).then(r=>r.text());
JSON.stringify({
 keyframes:[...css.matchAll(/@keyframes\s+([\w-]+)\{([^@]{0,260})/g)].map(m=>m[1]+':'+m[2]),
 transitions:[...new Set([...css.matchAll(/transition:([^;}]{4,110})/g)].map(m=>m[1]))],
 easings:[...new Set([...css.matchAll(/cubic-bezier\([^)]+\)/g)].map(m=>m[0]))],
 vars:[...css.matchAll(/(--[\w-]+):\s*([^;}]+)/g)].map(m=>m[1]+':'+m[2]),
 media:[...new Set([...css.matchAll(/@media[^{]+/g)].map(m=>m[0]))]
})
```

## 4. Grep source for behaviours
Search the JS text for: `IntersectionObserver`, `rootMargin`, `requestAnimationFrame`, `addEventListener("wheel"`, `matchMedia`, `prefers-reduced-motion`, `getContext("webgl`, `AudioContext`, `sessionStorage`, `localStorage`, `showModal`, `inert`, `aria-`, `view-transition`, `pageswap`, `animate(`. Each hit is a candidate item.

## 5. Colours and type (optional)
```js
const cs=getComputedStyle(document.body);
({bg:cs.backgroundColor,color:cs.color,font:cs.fontFamily,h1:getComputedStyle(document.querySelector('h1')).fontSize})
```
Also read `:root` custom properties from the CSS.

## 6. Live walk checklist (per page)
- Screenshot top, then every screen while scrolling.
- Hover every link, button, card and image. Note cursor change, colour, transform.
- Click every button, tab, accordion, toggle. Note state, focus, aria changes.
- Open menu, dialogs and forms; submit with empty and invalid values; note messages.
- Resize to about 390px wide; note what changes (menu, layout, effects dropped).
- Press Tab through the page; note focus order and skip link.
- Reduce motion if the tool allows; note what turns off.

## 7. Limits
- Some sites block automated browsing; say so and stop for that page.
- Pages behind login are out of scope unless the user is signed in and asks.
- Do not download or reuse the site's images, fonts or text in the output.
