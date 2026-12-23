/* © 2026 Zia Khan (ziak6666@gmail.com). All rights reserved. */
/* The 3D studio at the top of every page. Each page describes its own set in window.STUDIO (see src/build.py). */
(async () => {
const Q = window.STUDIO, stage = document.getElementById('set'), root = document.documentElement;
const still = matchMedia('(prefers-reduced-motion: reduce)').matches, C = CANNON, pause = () => new Promise(r => setTimeout(r));
const DATA = {}, waiting = {};
const load = k => fetch(Q.up + 'assets/studio/m/' + k + '.bin'), again = k => new Promise(r => setTimeout(r, 700)).then(() => load(k));
const need = k => waiting[k] = waiting[k] || (Q.get[k] || load(k)).catch(() => again(k)).catch(() => again(k)).then(async r => { if (!r.ok) throw Error('model ' + k); DATA[k] = unpack(await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); });
/* model file: json header, then per part: positions (delta, split bytes), normals (octahedral), triangles */
function unpack(buf) {
  const B = new Uint8Array(buf), n = new DataView(buf).getUint32(0, true), o = JSON.parse(new TextDecoder().decode(B.subarray(4, 4 + n))), un = z => (z >>> 1) ^ -(z & 1); let at = 4 + n;
  for (const e of o.parts) {
    const c = e.v, p = e.pos = new Float32Array(c * 3), m = e.nor = new Float32Array(c * 3), t = e.idx = new Uint16Array(e.x);
    for (let k = 0; k < 3; k++) for (let i = 0, a = 0; i < c; i++) { a = (a + un(B[at + k * c + i] | B[at + (3 + k) * c + i] << 8)) << 16 >> 16; p[i * 3 + k] = a * o.q; } at += c * 6;
    for (let i = 0, a = 0, b = 0; i < c; i++) { a = (a + un(B[at + i])) << 24 >> 24; b = (b + un(B[at + c + i])) << 24 >> 24; let x = a / 127, y = b / 127; const z = 1 - Math.abs(x) - Math.abs(y); if (z < 0) { const s = (1 - Math.abs(y)) * (x < 0 ? -1 : 1); y = (1 - Math.abs(x)) * (y < 0 ? -1 : 1); x = s; } const l = Math.hypot(x, y, z) || 1; m[i * 3] = x / l; m[i * 3 + 1] = y / l; m[i * 3 + 2] = z / l; } at += c * 2;
    for (let i = 0, h = 0; i < e.x; i++) { const v = h - (B[at + i] | B[at + e.x + i] << 8); if (v === h) h++; t[i] = v; } at += e.x * 2;
  }
  return o;
}
const lang = () => document.documentElement.lang === 'ar' ? 'ar' : 'en';


/* ---------- studio: one seamless sheet in two colours ---------- */
const [BLUE, ORANGE] = Q.tone, SPLIT = Q.split ?? -99;
let tall = false;
const sheet = (() => {   // floor, a curve, then wall
  const P = [], N = [], I = [], prof = [[16, 0]], r = 3.2, zb = -3.4;
  for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI / 2; prof.push([zb - Math.sin(a) * r, r - Math.cos(a) * r]); }
  prof.push([zb - r, 16]);
  prof.forEach(([z, y], i) => { const p = prof[Math.max(0, i - 1)], q = prof[Math.min(prof.length - 1, i + 1)], n = V(0, -(q[0] - p[0]), q[1] - p[1]).normalize(); for (const x of [-24, 24]) { P.push(x, y, z); N.push(0, i === 0 ? 1 : n.y, i === 0 ? 0 : n.z); } });
  for (let i = 0; i < prof.length - 1; i++) { const a = i * 2; I.push(a, a + 1, a + 3, a, a + 3, a + 2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setIndex(I); return g;
})();
S.background.set(BLUE);
const paperMat = std(0xffffff, .9, 0, { envMapIntensity: .3 }), cutU = { uSchool: { value: new THREE.Color(BLUE) }, uWork: { value: new THREE.Color(ORANGE) }, uCut: { value: new THREE.Vector4(1, 0, 0, SPLIT) } };
paperMat.onBeforeCompile = q => { Object.assign(q.uniforms, cutU);
  q.vertexShader = q.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSheet;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvSheet = position;');
  q.fragmentShader = q.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vSheet; uniform vec3 uSchool, uWork; uniform vec4 uCut;').replace('#include <color_fragment>', 'float side = dot(vSheet, uCut.xyz) - uCut.w, soft = fwidth(side); diffuseColor.rgb = mix(uSchool, uWork, smoothstep(-soft, soft, side));'); };
const floor = new THREE.Mesh(sheet, paperMat); floor.receiveShadow = true; paperMat.side = THREE.DoubleSide; S.add(floor);

{ const es = new THREE.Scene(), b = (w, h, d, c, i, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), glow(c, i)); m.position.set(x, y, z); es.add(m); };
  es.background = new THREE.Color(.55, .56, .6);
  b(9, .1, 5, 0xffffff, 7, -1, 8, 3); b(.1, 7, 4, 0xffffff, 4.5, -10, 4, 3); b(.1, 7, 1.4, 0xffffff, 7, 10, 4, 4); b(3, 5, .1, 0xffffff, 2.2, 3, 4, 11);
  b(12, .1, 24, BLUE, .8, -7, -2, 0); b(14, .1, 24, ORANGE, .8, 6, -2, 0); b(12, 10, .1, BLUE, .7, -7, 3, -10); b(14, 10, .1, ORANGE, .7, 6, 3, -10);
  S.environment = new THREE.PMREMGenerator(R).fromScene(es, .012, .1, 60).texture; R.setRenderTarget(null); }
for (const [x, y, z] of [[-4.6, 11, 7.4], [-5.8, 11.4, 6.4], [-5.2, 10.4, 8.2]]) {   // three lamps close together make one soft shadow
  const l = new THREE.DirectionalLight(0xfffaf2, 1.12); l.position.set(x, y, z); l.castShadow = true; l.shadow.mapSize.setScalar(root.classList.contains('tall') ? 1024 : 2048); l.shadow.radius = 4; l.shadow.normalBias = .055; l.shadow.bias = -.0004;
  Object.assign(l.shadow.camera, { left: -9, right: 9, top: 8, bottom: -7, near: 2, far: 30 }); S.add(l);
}

/* ---------- models ---------- */
const LOOK = {   // nicer surfaces for the hero parts
  candy_red: { color: 0xe3130f, roughness: .22, metalness: .1, clearcoat: 1, clearcoatRoughness: .05 }, dbody: { color: 0xffffff, roughness: .25, clearcoat: 1 }, dprop: { color: 0xdfeaf2, roughness: .3 },
  rorange: { color: 0xff7a00, roughness: .28, metalness: 0, clearcoat: 1 }, rorange2: { color: 0xff7a00, roughness: .28, metalness: 0, clearcoat: 1 }, rorange3: { color: 0xff7a00, roughness: .28, metalness: 0, clearcoat: 1 },
  bulbon: { glass: 1 }, stemglass: { glass: 1 }, filon: { glow: 22 }, mcupcb: { color: 0x0b3fb0, roughness: .35, clearcoat: .6 }, letter: { color: 0xffffff, roughness: .32, metalness: 0, clearcoat: .7, clearcoatRoughness: .06, envMapIntensity: .5 },
};
function model(k, scale) {
  const o = DATA[k], g = new THREE.Group(), sub = {};
  for (const e of o.parts) {
    const q = new THREE.BufferGeometry(), sc = scale / (o.scale || 60000);
    q.setAttribute('position', new THREE.BufferAttribute(e.pos.map(v => v * sc), 3)); q.setAttribute('normal', new THREE.BufferAttribute(e.nor.slice(), 3)); q.setIndex(new THREE.BufferAttribute(e.idx, 1));
    const m = new THREE.MeshPhysicalMaterial({ roughness: e.r, metalness: e.m, envMapIntensity: .5 + .5 * e.m }); m.color.setRGB(...e.c.slice(0, 3)); if (e.e) { m.emissive.setRGB(...e.e); } if (e.c[3] < 1) { m.transparent = true; m.opacity = e.c[3]; }
    if (k === 'jet') m.side = THREE.DoubleSide; const L = LOOK[e.k]; if (L) { if (L.glass) Object.assign(m, { transparent: true, opacity: .34, envMapIntensity: 1.5, roughness: .03, metalness: 0, clearcoat: 1, depthWrite: false, side: THREE.DoubleSide }), m.color.set(0x000000), m.emissive.setRGB(1.5, .95, .3); else if (L.glow) m.emissive.setRGB(L.glow, L.glow * .55, L.glow * .15); else { const { color, ...rest } = L; Object.assign(m, rest); m.color.set(color); } }
    const me = new THREE.Mesh(q, m); me.castShadow = !(L && L.glass); me.receiveShadow = !(L && L.glass);
    if (e.g) { (sub[e.g] = sub[e.g] || new THREE.Group()).add(me); } else g.add(me);
  }
  for (const n in sub) {   // spinning parts turn around their own centre
    const h = sub[n], bb = new THREE.Box3().setFromObject(h), c = n === 'fan' ? V(...o.fan).multiplyScalar(scale) : bb.getCenter(V()); h.children.forEach(m => m.geometry.translate(-c.x, -c.y, -c.z)); h.position.copy(c); g.add(h);
  }
  if (k === 'drone') for (const n in sub) { const d = new THREE.Mesh(new THREE.CircleGeometry(.155 * scale, 40), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .16, side: THREE.DoubleSide, depthWrite: false })); d.rotation.x = -Math.PI / 2; sub[n].add(d); }
  g.userData.sub = sub; return g;
}
const bx = (w, h, d) => new C.Box(new C.Vec3(w / 2, h / 2, d / 2));
const world = new C.World({ gravity: new C.Vec3(0, -14, 0) }); world.allowSleep = true; world.solver.iterations = 18; world.defaultContactMaterial.friction = .42; world.defaultContactMaterial.restitution = .22; world.defaultContactMaterial.contactEquationStiffness = 4e6;
const wall = (w, h, d, x, y, z) => { const b = new C.Body({ mass: 0, shape: bx(w, h, d), position: new C.Vec3(x, y, z) }); world.addBody(b); return b; };
wall(60, 2, 40, 0, -1, 0); const wB = wall(60, 20, 1, 0, 9, -4.1); const wL = wall(1, 20, 40, -8, 9, 0), wR = wall(1, 20, 40, 8, 9, 0), wF = wall(60, 20, 1, 0, 9, 5);

let T = [];   // everything that can be picked up
function thing(k, mesh, mass, shapes, name, url, more) {
  const b = new C.Body({ mass, linearDamping: .04, angularDamping: .18, sleepSpeedLimit: .12, sleepTimeLimit: .6 });
  for (const [s, p, q] of shapes) b.addShape(s, p && new C.Vec3(...p), q);
  world.addBody(b); S.add(mesh); const t = { k, mesh, b, name, url, up: new THREE.Box3().setFromObject(mesh).max.y, ...more }; mesh.traverse(o => { o.userData.t = t; }); T.push(t); b.addEventListener('collide', e => { if (!ac || !sound) return; const v = Math.abs(e.contact.getImpactVelocityAlongNormal()); if (v > .9) knock(t, v); }); return t;
}
const boxOf = (k, s) => { const z = DATA[k].size; return [[bx(z[0] * s, z[1] * s, z[2] * s)]]; };

/* the page's title in big letters: English letter by letter, Arabic word by word */
let lettersFor = '';
async function letters() {
  const key = lang() + tall; if (key === lettersFor) return false; lettersFor = key;
  const rows = Q.letters[lang()] ? Q.letters[lang()][tall ? 'tall' : 'wide'] : Q.letters.en[tall ? 'tall' : 'wide'];
  await Promise.all(rows.flatMap(r => r.t).filter(k => k !== ' ').map(need)); if (key !== lettersFor) return false;
  for (const t of T.filter(t => t.letter)) { world.removeBody(t.b); S.remove(t.mesh); t.mesh.traverse(o => { if (o.isMesh) { o.geometry.dispose(); o.material.dispose(); } }); } T = T.filter(t => !t.letter);
  for (const r of rows) {
    let x = 0; const at = []; for (const k of r.t) { if (k === ' ') { x += (r.gap ?? .6) - .1; continue; } const w = DATA[k].size[0] * r.h; at.push([k, x + w / 2, w]); x += w + .1; }
    const x0 = r.x ?? -(x - .1) / 2; for (const [k, cx, w] of at) thing(k, model(k, r.h), 5 * r.h / 1.5 * Math.max(1, w / 1.6), [[bx(w, r.h, .38 * r.h)]], null, null, { letter: 1, home: [x0 + cx, r.h / 2, r.z] });
  }
  return true;
}

const MASS = { v8: 26, robot: 9, drone: 2, plane: 3, bulb: 1, mcu: 1, transistor: .6, resistor: .5, jet: 40, spanner: 2, mallet: 2, pliers: 1.6, ratchet: 1.8, driver: 1, hex: .6, camera: 2.4, phones: 1.6, radio: 1.4, pump: 7, ecu: 3, pos: 1, chair: 8, trolley: 6, wet: 1.6, milk: 1.1, can: .5, ext: 4, cake: 1.5, carton: 2, forklift: 9, helmet: .8, cone: .9, drum: 4, jack: 5 };
const pics = {}; for (const i of Q.items) if (i.img) pics[i.img] = pics[i.img] || new THREE.TextureLoader().loadAsync(i.img);   // everything downloads side by side
const first = letters(); await Promise.all(Q.items.filter(i => !i.img).map(i => need(i.m)));
for (const it of Q.items) {
  if (it.img) continue; const k = it.m, s = it.s, mesh = model(k, s), z = DATA[k].size.map(v => v * s); let sh = boxOf(k, s);
  if (k === 'bulb') sh = [[new C.Sphere(z[0] / 2), [0, z[1] / 2 - z[0] / 2, 0]], [new C.Cylinder(.14 * s, .12 * s, .42 * s, 12), [0, -z[1] / 2 + .21 * s, 0]]];
  if (k === 'robot') sh = [[bx(.42 * s, .3 * s, .42 * s), [-.2 * s, -.35 * s, 0]], [bx(.14 * s, .55 * s, .16 * s), [-.2 * s, .1 * s, 0]], [bx(.7 * s, .13 * s, .15 * s), [.1 * s, .42 * s, 0]]];
  if (k === 'jet') sh = [[bx(s * .96, .47 * s, .47 * s), [0, -.088 * s, -.113 * s]]];
  if (k === 'mallet') sh = [[bx(z[0], z[1], .28 * s), [0, 0, -z[2] / 2 + .14 * s]], [bx(.09 * s, .09 * s, z[2] * .95)]];
  if (k === 'phones') sh = [[new C.Cylinder(.24 * s, .24 * s, .05 * s, 18), [0, -z[1] / 2 + .025 * s, 0]], [bx(z[0], .34 * s, z[2] * .6), [0, -.02 * s, 0]], [bx(.5 * s, .2 * s, .12 * s), [0, z[1] / 2 - .1 * s, 0]]];
  if (k === 'cone') sh = [[new C.Cylinder(.08 * s, .3 * s, z[1], 14)], [bx(z[0], .06 * s, z[2]), [0, -z[1] / 2 + .03 * s, 0]]];
  if (k === 'can' || k === 'milk' || k === 'cake' || k === 'drum') sh = [[new C.Cylinder(z[0] / 2, z[0] / 2, z[1], 18)]];
  if (k === 'ext') sh = [[new C.Cylinder(.18 * s, .18 * s, z[1], 16), [-.03 * s, 0, 0]]];
  if (k === 'transistor') sh = [[bx(z[0], .36 * s, z[2]), [0, z[1] / 2 - .18 * s, 0]], [bx(z[0] * .8, .6 * s, .05 * s), [0, -.18 * s, 0]]];
  if (k === 'plane') sh = [[bx(z[0], .3 * s, .3 * s)], [bx(.25 * s, .08 * s, z[2])]];
  thing(k, mesh, MASS[k] || 1, sh, it.name, it.url, { it });
  if (k === 'bulb') { const warm = new THREE.PointLight(0xffc46b, 5, 4, 1.8); warm.position.y = .2; mesh.add(warm); }
}
const picture = async (src, w, h, k = .95) => { const t = await pics[src]; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const iw = t.image.width / t.image.height, a = w / h; if (iw > a) { t.repeat.x = a / iw; t.offset.x = (1 - t.repeat.x) / 2; } else { t.repeat.y = iw / a; t.offset.y = 1 - t.repeat.y; } return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: k, roughness: .2 })); };
await Promise.all(Q.items.filter(i => i.img).map(async it => {
  const g = new THREE.Group(), s = it.s || 1; let sh;
  if (it.m === 'laptop') {   // a real screen from the course
    const w = 1.75 * s, d = 1.18 * s, dark = phy(0x24262a, .38, .75, { clearcoat: .3 }); M(g, box(w, .07, d, .03), dark, 0, 0, 0);
    const keys = tex(1024, 640, (c, W, H) => { c.fillStyle = '#1b1c1f'; c.fillRect(0, 0, W, H); c.fillStyle = '#34373c'; for (let r = 0; r < 5; r++) for (let i = 0; i < 14; i++) rr(c, 40 + i * 68, 36 + r * 68, 58, 58, 9); rr(c, 330, 420, 364, 190, 16); });
    M(g, new THREE.PlaneGeometry(w * .92, d * .86), std(0xffffff, .6, 0, { map: keys }), 0, .0365, .02, -Math.PI / 2);
    const lid = G(g, 0, .03, -d / 2 + .02); lid.rotation.x = -.32; M(lid, box(w, d, .05, .022), dark, 0, d / 2, 0); const p = await picture(it.img, w * .95, d * .92); p.position.set(0, d / 2, .0262); lid.add(p);
    sh = [[bx(w, .08, d)], [bx(w, d, .07), [0, d / 2 * .95 + .03, -d / 2 - .17 * s], new C.Quaternion().setFromEuler(-.32, 0, 0)]];
  } else {   // storyboard: a clipboard on a stand
    const w = 1.62 * s, h = 1.24 * s, wood = phy(0xb9793f, .55, 0, { clearcoat: .3, map: (seed = 5, tex(256, 256, (c, W, H) => { c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(90,45,10,${rnd() * .16})`; c.fillRect(0, rnd() * H, W, rnd() * 3 + .5); } })) }), steel = std(0xd5d9de, .25, 1);
    const f = G(g, 0, .02, .2 * s); f.rotation.x = -.42; M(f, box(w, h, .05, .022), wood, 0, h / 2, 0); const p = await picture(it.img, w * .92, w * .92 * .707, .9), pt = p.material.emissiveMap; pt.repeat.multiplyScalar(.72); pt.offset.set(.02, .98 - pt.repeat.y); p.position.set(0, h * .455, .0275); f.add(p); M(f, box(w * .34, .1 * s, .07, .03), steel, 0, h * .945, .035); M(f, cyl(.035 * s, .035 * s, w * .3, 24), steel, 0, h * .985, .06, 0, 0, Math.PI / 2);
    M(g, box(w * .2, h * .9, .035, .015), wood, 0, h * .42, -.5 * s, .28); M(g, box(w * .6, .04, .75 * s, .015), wood, 0, .02, -.18 * s);
    sh = [[bx(w, .06, .85 * s), [0, .03, -.15 * s]], [bx(w, h, .07), [0, h * .47, -.02 * s], new C.Quaternion().setFromEuler(-.42, 0, 0)]];
  }
  thing(it.m, g, 4, sh, it.name, it.url, { it });
}));

const setQ = (b, yaw, roll) => { const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, yaw, 0)).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(roll ? 0 : 0, 0, roll || 0))); b.quaternion.set(q.x, q.y, q.z, q.w); };
let landing = 0;
function place(drop) {
  release(); landing = drop ? 3 : 0; R.shadowMap.needsUpdate = true; let n = 0, i = 0;
  for (const t of T) {
    const b = t.b; let plan = t.it && t.it[tall ? 'tall' : 'wide']; if (t.it && !plan) { if (!t.off) world.removeBody(b); t.off = true; t.mesh.visible = false; continue; } if (t.off) { world.addBody(b); t.off = false; t.mesh.visible = true; } b.velocity.setZero(); b.angularVelocity.setZero(); b.wakeUp(); if (drop && !(t.it && t.it.fly)) { b.fixedRotation = true; b.updateMassProperties(); } let x, y, z;
    if (t.letter) { [x, y, z] = t.home; setQ(b, 0); y += drop ? 2.6 + i++ * .75 : .01; }
    else if (t.it.fly) { t.hov = plan = [...plan]; if (lang() === 'ar' && !tall && Q.split === undefined) plan[0] *= -1; [x, y, z] = plan; if (drop) y = 12; setQ(b, plan[3]); }   // plan: x, height, z, turn
    else { const s = new THREE.Box3(); setQ(b, plan[2], plan[3]); t.mesh.quaternion.copy(b.quaternion); t.mesh.position.set(0, 0, 0); s.setFromObject(t.mesh); x = plan[0]; z = plan[1]; y = -s.min.y + .02 + (drop ? 4.5 + (n++ % 6) * 1.2 : 0); }   // plan: x, z, turn, roll
    b.position.set(x, y, z); b.previousPosition.copy(b.position); b.interpolatedPosition.copy(b.position);
  }
}

function release() { landing = 0; for (const t of T) if (t.b.fixedRotation) { t.b.fixedRotation = false; t.b.updateMassProperties(); t.b.wakeUp(); } }

/* ---------- size and camera ---------- */
let W = 1, H = 1, pr = Math.min(devicePixelRatio || 1, root.classList.contains('tall') ? 2 : 1.75); const eye = V(), aim = V();
function fit() {
  W = stage.clientWidth; H = stage.clientHeight; const was = tall; tall = root.classList.contains('tall');
  R.setPixelRatio(pr); R.setSize(W, H, false); Post.size(W * pr | 0, H * pr | 0); cam.aspect = W / H;
  if (tall) { cam.fov = 2 * Math.atan(.218 / cam.aspect) * 180 / Math.PI; aim.set(0, .2, Q.aimTall ?? .72); eye.set(0, 14.6, 12.4 + aim.z); cutU.uCut.value.set(0, 0, 1, Q.split === undefined ? -99 : .3); wL.position.x = -4.2; wR.position.x = 4.2; wB.position.z = -5.2; wF.position.z = 6.6; }
  else { cam.fov = 2 * Math.atan(Math.tan(13.5 * Math.PI / 180) * Math.max(1, 1.76 / cam.aspect)) * 180 / Math.PI; eye.set(0, 6.96, 16.36); aim.set(0, .72, .3); cutU.uCut.value.set(1, 0, 0, SPLIT); wL.position.x = -8.7; wR.position.x = 8.7; wB.position.z = -4.1; wF.position.z = 5.5; }
  floor.material.needsUpdate = false; cam.updateProjectionMatrix(); return was !== tall;
}

/* ---------- hands ---------- */
const ray = new THREE.Raycaster(), ptr = new THREE.Vector2(9, 9), plane = new THREE.Plane(), wallPlane = new THREE.Plane(), hit = V(); let held = null, down = null, look = { x: 0, y: 0 }, open = null, hot = null;
const tag = $('#tag'), tagName = $('#tagname');
const at = e => { const r = cv.getBoundingClientRect(); ptr.set((e.clientX - r.left) / W * 2 - 1, -((e.clientY - r.top) / H) * 2 + 1); };
const pick = () => { ray.setFromCamera(ptr, cam); const h = ray.intersectObjects(T.filter(t => !t.off).map(t => t.mesh), true)[0]; return h ? { t: h.object.userData.t, p: h.point } : null; };
cv.addEventListener('pointerdown', e => { at(e); const h = pick(); down = { x: e.clientX, y: e.clientY, t: performance.now(), h }; if (!h) { show(null); return; } cv.setPointerCapture(e.pointerId); if (e.pointerType === 'touch') { down.touch = 1; clearTimeout(press); press = setTimeout(() => { if (down && down.h === h && !held) grab(h); }, 140); } else grab(h); });
/* fingers: a quick swipe scrolls the page; a sideways pull or a short press picks the thing up */
let press = 0; const grab = h => { release(); wake(); held = h.t; held.b.wakeUp(); held.grab = held.mesh.worldToLocal(h.p.clone()); plane.setFromNormalAndCoplanarPoint(V(0, 1, .42).normalize(), h.p); hit.copy(h.p); cv.style.cursor = 'grabbing'; $('#hint').classList.add('gone'); };
cv.addEventListener('touchmove', e => { if (held && e.cancelable) e.preventDefault(); }, { passive: false }); cv.addEventListener('contextmenu', e => { if (down && down.touch) e.preventDefault(); });
cv.addEventListener('pointermove', e => { at(e); look = { x: ptr.x, y: ptr.y }; if (down && down.touch && !held && down.h && Math.abs(e.clientX - down.x) > 8) grab(down.h); if (held) { ray.setFromCamera(ptr, cam); const back = tall ? -4 : -2.6; let p = ray.ray.intersectPlane(plane, V()); if (!p || p.z < back) p = ray.ray.intersectPlane(wallPlane.set(V(0, 0, 1), -back), V()); if (p) hit.copy(p).setY(clamp(p.y, .15, 6)); } else if (e.pointerType === 'mouse') { const h = pick(); hot = h && h.t.name ? h.t : null; cv.style.cursor = h ? 'grab' : 'default'; if (hot && !open) label(hot); else if (!open) tag.hidden = true; } });
const drop = e => { clearTimeout(press); if (ac && ac.state === 'suspended') ac.resume(); if (down && down.h && Math.hypot(e.clientX - down.x, e.clientY - down.y) < 7 && performance.now() - down.t < 400) show(down.h.t.name ? down.h.t : null); held = null; down = null; cv.style.cursor = 'grab'; };
cv.addEventListener('pointerup', drop); cv.addEventListener('pointercancel', () => { clearTimeout(press); held = null; down = null; });
const label = t => { tagName.textContent = t.name[lang() === 'ar' ? 1 : 0]; tag.href = t.url; tag.hidden = false; tag.t = t; };
const show = t => { open = t; tag.classList.toggle('open', !!t); if (t) label(t); else tag.hidden = true; };
tag.onclick = () => { if (window.goatcounter && goatcounter.count) goatcounter.count({ path: 'studio-' + tag.t.k, title: 'Opened from the 3D studio: ' + tag.t.name[0], event: true }); if (tag.hash) setTimeout(() => show(null)); };
$('#tidy').onclick = () => { wake(); show(null); place(true); };

/* ---------- sounds ---------- */
let ac = null, sound = true, lastHit = 0; const METAL = new Set(['v8', 'jet', 'spanner', 'pliers', 'drone', 'resistor', 'transistor', 'ratchet', 'pump', 'trolley', 'can', 'ext', 'drum', 'jack', 'forklift']);
const wake = () => { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); };
function knock(t, v) {
  const now = ac.currentTime; if (now - lastHit < .035) return; lastHit = now; const m = t.b.mass, g = ac.createGain(), k = clamp(v / 9, .03, .5), len = METAL.has(t.k) ? .5 : .16; g.connect(ac.destination); g.gain.setValueAtTime(k * .5, now); g.gain.exponentialRampToValueAtTime(.0001, now + len);
  const base = clamp(420 / Math.cbrt(m), 90, 520); for (const [q, a] of METAL.has(t.k) ? [[1, .5], [3.1, .4], [5.9, .22]] : [[.6, 1], [1.4, .3]]) { const o = ac.createOscillator(), h = ac.createGain(); o.type = METAL.has(t.k) ? 'sine' : 'triangle'; o.frequency.setValueAtTime(base * q * (t.k === 'spanner' || t.k === 'pliers' ? 2.2 : 1), now); if (!METAL.has(t.k)) o.frequency.exponentialRampToValueAtTime(base * q * .5, now + len); h.gain.value = a; o.connect(h).connect(g); o.start(now); o.stop(now + len); }
}
$('#snd').onclick = () => { sound = !sound; $('#snd').setAttribute('aria-pressed', sound); if (sound) wake(); };

/* ---------- loop ---------- */
let tick = 0, last = 0, acc = 0, time = 0, slow = 0, rev = 0; const f = new C.Vec3(), wp = V(), v3 = V();
function step(dt) {
  if (held) {   // a spring with limited force: heavy things lag behind
    const b = held.b, m = b.mass; wp.copy(held.grab).applyQuaternion(held.mesh.quaternion); const rx = wp.x, ry = wp.y, rz = wp.z; b.wakeUp();
    const F = V(hit.x - b.position.x - rx, hit.y - b.position.y - ry, hit.z - b.position.z - rz).multiplyScalar(m * 150).add(V(-b.velocity.x, -b.velocity.y + 0, -b.velocity.z).multiplyScalar(m * 17)); F.y += m * 14; F.clampLength(0, m * 14 + 330); f.set(F.x, F.y, F.z); b.applyForce(f, new C.Vec3(rx * .35, ry * .35, rz * .35)); b.angularVelocity.scale(.965, b.angularVelocity);
  }
  for (const d of T) if (d.hov && d !== held) {   // drone and plane always fly home, upright
    const b = d.b, m = b.mass, o = d.hov; b.wakeUp(); f.set((o[0] + Math.sin(time * .7 + o[0]) * .28 - b.position.x) * m * 7 - b.velocity.x * m * 3.4, (o[1] + (landing > 1.3 ? 9 : 0) + Math.sin(time * 1.3 + o[0]) * .09 - b.position.y) * m * 11 - b.velocity.y * m * 4 + m * 14, (o[2] - b.position.z) * m * 7 - b.velocity.z * m * 3.4);
    b.applyForce(f); const up = b.vectorToWorldFrame(new C.Vec3(0, 1, 0)), fw = b.vectorToWorldFrame(new C.Vec3(1, 0, 0)), w = b.angularVelocity, a = Math.atan2(fw.z, fw.x) + o[3];
    b.torque.x += -up.z * 6 - w.x * 1.6 + b.velocity.z * .5; b.torque.z += up.x * 6 - w.z * 1.6 - b.velocity.x * .5; b.torque.y += Math.atan2(Math.sin(a), Math.cos(a)) * 1.4 - w.y * 1.2;
  }
  if (landing && (landing -= dt) <= 0) release();
  world.step(dt);
  for (const t of T) if (!t.off) if (t.b.position.y < -3 || Math.abs(t.b.position.x) > 14 || t.b.position.y > 20) { t.b.position.set(0, 5, 1); t.b.velocity.setZero(); }
}
function frame(ms) {
  requestAnimationFrame(frame); const dt = Math.min(.05, (ms - last) / 1000 || .016); last = ms; time += dt; if (document.hidden || document.body.classList.contains('playing')) return;
  if (cv.getBoundingClientRect().bottom > 0) {
    acc = Math.min(acc + dt, .06); while (acc >= 1 / 120) { step(1 / 120); acc -= 1 / 120; }
    for (const t of T) { t.mesh.position.copy(t.b.position); t.mesh.quaternion.copy(t.b.quaternion); }
    for (const t of T) if (t.k === 'drone') for (const n in t.mesh.userData.sub) t.mesh.userData.sub[n].rotation.y += dt * 34;
    if (jet) { rev += ((held === jet || hot === jet ? 16 : 2.4) - rev) * dt * 1.4; jet.mesh.userData.sub.fan.rotation.x += rev * dt; }
    const k = 1 - Math.exp(-dt * 3); cam.position.lerp(v3.set(eye.x + look.x * (tall ? .4 : 1.5), eye.y + look.y * .5, eye.z), last && cam.position.lengthSq() > 1 ? k : 1); cam.lookAt(aim);
    if (!tag.hidden && tag.t) { const p = tag.t.mesh.position.clone(); p.y += tag.t.up; p.project(cam); const w = tag.offsetWidth; tag.style.transform = `translate(${clamp((p.x * .5 + .5) * W - w / 2, 12, W - w - 12) | 0}px,${clamp((-p.y * .5 + .5) * H - 52, tall ? 8 : 70, H - (tall ? 54 : 150)) | 0}px)`; }
    const busy = held || landing || T.some(t => !t.off && !t.hov && t.b.sleepState !== 2); if (busy || jet && (held === jet || hot === jet) || ++tick % (tall ? 3 : 2) === 0) R.shadowMap.needsUpdate = true;   // resting things keep their shadow
    Post.render(time);
    if (dt > .03) { if (++slow > 40 && pr > .8) { pr = Math.max(.8, pr * .84); slow = 0; fit(); } } else slow = Math.max(0, slow - .5);
  }
}
const settle = () => { place(false); for (let i = 0; i < 90; i++) step(1 / 120); for (const t of T) { t.mesh.position.copy(t.b.position); t.mesh.quaternion.copy(t.b.quaternion); } };
fit(); await first; await letters(); const jet = T.find(t => t.k === 'jet'); settle();   // starts exactly like the picture it replaces
cam.position.copy(eye); cam.lookAt(aim);
new MutationObserver(async () => { show(null); if (await letters()) place(!still); }).observe(root, { attributes: true, attributeFilter: ['lang'] });
new ResizeObserver(async () => { if (fit()) { await letters(); place(false); } }).observe(stage);
window.BENCH = { get T() { return T; }, cam, world, place, step, Post, S, R, settle, eye, aim };
R.setRenderTarget(Post.main); await Promise.race([R.compileAsync(S, cam), new Promise(r => setTimeout(r, 6000))]); R.setRenderTarget(null);
Post.render(0); document.body.classList.remove('flat', 'loading'); document.body.classList.add('ready'); requestAnimationFrame(t => { last = t; frame(t); });
if (!still) setTimeout(() => { if (held || landing) return; landing = 1.2; T.filter(t => t.letter).forEach((t, i) => { t.b.fixedRotation = true; t.b.updateMassProperties(); setTimeout(() => { if (landing) { t.b.wakeUp(); t.b.velocity.y = 3.4; } }, i * 70); }); }, 900);   // a small hop says: this is alive
})().catch(e => { console.error(e); document.body.classList.remove('ready', 'loading'); document.body.classList.add('flat'); });
