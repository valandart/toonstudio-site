import os, subprocess
d = os.path.expanduser('~/projects/toonstudio-site-v3')
for ext, base in (('mp4', 'videos'), ('webp', 'images')):
    subprocess.run(['curl', '-s', '-o', f'{d}/v/spine-svg-export.{ext}', f'https://toonstudio.ai/{base}/clips/spine-svg-export.{ext}'])
s = open(d + '/index_v4.html').read() if os.path.exists(d + '/index_v4.html') else open(d + '/index.html').read()
if not os.path.exists(d + '/index_v4.html'):
    open(d + '/index_v4.html', 'w').write(s)

CSS = r'''
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:0;max-width:1500px;margin:0 auto;padding:90px 32px 40px}
.stats div{padding:0 28px;border-left:1px solid var(--line)}.stats div:first-child{border:0;padding-left:0}
.stats b{display:block;font-size:clamp(52px,7vw,116px);letter-spacing:-.055em;font-weight:500;line-height:.9;background:linear-gradient(180deg,#fff,#7be8bd);-webkit-background-clip:text;background-clip:text;color:transparent}
.stats span{display:block;color:var(--mut);font-size:16px;line-height:1.45;margin-top:14px;max-width:340px}
.stats em{font-style:normal;color:var(--ink)}
.gal{padding:130px 0 0;overflow:hidden}.gal .ht{padding:0 32px;max-width:1500px;margin:0 auto 34px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px}
.gal h2{font-size:clamp(34px,4.6vw,70px);max-width:14ch}.gal .ht p{color:var(--mut);font-size:17px;max-width:420px;line-height:1.45}
.strip{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 32px 18px;scrollbar-width:none}.strip::-webkit-scrollbar{display:none}
.clip{flex:0 0 min(640px,84vw);scroll-snap-align:start;border:1px solid #26302c;border-radius:20px;background:#0b100e;overflow:hidden}
.clip video{width:100%;aspect-ratio:16/9;object-fit:cover;background:#000}
.clip div{padding:16px 18px 18px;display:flex;justify-content:space-between;gap:14px;align-items:flex-start}.clip b{font-weight:500;font-size:19px;letter-spacing:-.02em}.clip span{color:var(--mut);font-size:14px;display:block;margin-top:4px;line-height:1.4}.clip em{font-style:normal;color:var(--acc);font-family:'JetBrains Mono',monospace;font-size:11px;white-space:nowrap;margin-top:6px}
.roles{max-width:1500px;margin:auto;padding:150px 32px 0}
.roles h2{font-size:clamp(36px,5.2vw,82px);max-width:15ch}.roles .lead{color:var(--mut);font-size:19px;line-height:1.45;max-width:620px;margin:20px 0 44px}
.rgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.rc{border:1px solid #232d29;border-radius:22px;background:linear-gradient(180deg,#0e1412,#0a0e0d);padding:22px;display:flex;flex-direction:column;min-height:440px;position:relative;overflow:hidden}
.rc:before{content:"";position:absolute;inset:0;background:radial-gradient(120% 50% at 0 0,#2fd1b61c,#0000 60%)}
.rc>*{position:relative}.rc .mono{color:var(--acc)}.rc h3{font-size:28px;font-weight:500;letter-spacing:-.035em;margin:8px 0 6px}.rc p{color:var(--mut);font-size:14.5px;line-height:1.45}
.rc ul{list-style:none;padding:0;margin:16px 0 0;display:flex;flex-direction:column;gap:8px}.rc li{font-size:14px;color:#cfd9d4;padding-left:18px;position:relative;line-height:1.35}.rc li:before{content:"";position:absolute;left:0;top:7px;width:8px;height:2px;background:var(--acc)}
.rc .mini{margin-top:auto;padding-top:18px}.pill{display:inline-flex;gap:8px;align-items:center;background:#131a17;border:1px solid #26302c;border-radius:99px;padding:7px 13px;font-size:12px;color:#cfe;margin:0 6px 6px 0}.pill i{width:7px;height:7px;border-radius:50%;background:var(--acc);box-shadow:0 0 10px var(--acc)}.pill.w i{background:#e9c46a;box-shadow:0 0 10px #e9c46a}
.sync{margin-top:34px;border:1px solid #232d29;border-radius:18px;padding:20px 22px;background:#0b100e}
.sync .row{display:grid;grid-template-columns:130px 1fr;gap:16px;align-items:center;margin:8px 0}.sync .row span{color:#9aa8a1;font-size:13px}
.sync .tk{height:26px;border-radius:7px;background:#111815;position:relative;overflow:hidden}.sync .tk i{position:absolute;top:4px;bottom:4px;border-radius:5px;background:linear-gradient(90deg,#14352d,var(--acc2))}
.sync p{margin-top:12px;color:var(--mut);font-size:14px}
.tmpl{max-width:1500px;margin:auto;padding:150px 32px 0;display:grid;grid-template-columns:1fr 1.1fr;gap:56px;align-items:center}
.tmpl h2{font-size:clamp(34px,4.8vw,76px);max-width:12ch}.tmpl .lead{color:var(--mut);font-size:18px;line-height:1.5;margin:20px 0 26px;max-width:520px}
.tmpl ul{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:12px}.tmpl li{font-size:16px;color:#cfd9d4;line-height:1.4;padding-left:22px;position:relative}.tmpl li:before{content:"";position:absolute;left:0;top:9px;width:10px;height:2px;background:var(--acc)}.tmpl li b{font-weight:500;color:#fff}
.form{border:1px solid #26302c;border-radius:24px;background:#0c1210;padding:22px;box-shadow:0 70px 130px -70px #2fd1b655}
.form .h{display:flex;justify-content:space-between;margin-bottom:16px;color:#9aa8a1}
.fs{display:grid;grid-template-columns:30px 1fr auto;gap:14px;align-items:center;padding:12px 14px;border-radius:12px;border:1px solid #1d2522;background:#101714;margin-bottom:8px;opacity:.4}
.fs.on{opacity:1;border-color:#2fd1b666}.fs.ok{opacity:.85}.fs i{width:26px;height:26px;border-radius:50%;border:1px solid #2b3733;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:11px;color:#9aa8a1}.fs.ok i{background:var(--acc);color:#04120d;border-color:var(--acc)}.fs b{font-weight:500;font-size:15px}.fs em{font-style:normal;color:var(--acc);font-family:'JetBrains Mono',monospace;font-size:11px}
.cmp{max-width:1300px;margin:auto;padding:150px 32px 0}.cmp h2{font-size:clamp(34px,4.6vw,72px);max-width:15ch;margin-bottom:12px}.cmp .lead{color:var(--mut);font-size:18px;max-width:640px;line-height:1.45;margin-bottom:34px}
.ct{border:1px solid #232d29;border-radius:22px;overflow:hidden}.cr{display:grid;grid-template-columns:150px 1fr 1fr 1.25fr;border-top:1px solid var(--line)}.cr:first-child{border:0}
.cr>div{padding:15px 18px;font-size:14px;color:#8d9a94;line-height:1.4}.cr>div:first-child{color:#6d7a74;font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;padding-top:18px}
.cr>div:last-child{color:#eef3f0;background:linear-gradient(90deg,#2fd1b614,#2fd1b60a)}.cr.hd>div{font-size:15px;font-weight:500;color:#cfd9d4;padding:20px 18px}.cr.hd>div:last-child{color:var(--acc)}
.legend{position:absolute;left:32px;bottom:70px;z-index:6;display:flex;gap:10px;flex-wrap:wrap;max-width:420px}.legend span{background:#0c1110b0;border:1px solid #ffffff22;border-radius:99px;padding:7px 13px;font-size:12px;color:#d3ded8}
@media(max-width:900px){.stats,.rgrid,.tmpl{grid-template-columns:1fr}.stats div{border:0;padding:0 0 24px}.cr{grid-template-columns:1fr}.cr>div:first-child{padding-bottom:0}.cr.hd{display:none}.gal .ht{flex-direction:column;align-items:flex-start}.legend{display:none}}
'''

STATS = '''<section class="stats"><div class="rv"><b data-n="1–2">1–2</b><span><em>months</em> for a new title's art, brief to playable build. The traditional pipeline takes six.</span></div><div class="rv"><b>3×</b><span><em>the titles a year</em> from the same art team and the same engine.</span></div><div class="rv"><b>Days</b><span><em>not weeks</em> for a full reskin or a seasonal edition. Minutes when it runs from a template.</span></div></section>
'''

def clip(f, t, sub, dur):
    return f'<div class="clip"><video muted loop playsinline preload="none" poster="v/{f}.webp" data-src="v/{f}.mp4"></video><div><p style="margin:0"><b>{t}</b><span>{sub}</span></p><em>{dur}</em></div></div>'

GAL = '''<section class="gal" id="motion"><div class="ht"><div><div class="mono eb">The platform, working</div><h2 data-split>The pipeline, in motion.</h2></div><p>Short loops of the real editor. Nothing is mocked up. Scroll sideways.</p></div><div class="strip" id="strip">''' + ''.join([
    clip('style-apply', 'Apply a trained style', 'Your look, held across every new image.', '17s'),
    clip('extract-symbols', 'Extract a symbol sheet into assets', 'One sheet in. Separate, named symbols out.', '27s'),
    clip('spine-frame-outputs', 'Stills that match the animation', 'Same rig, same render. Stills never drift.', '27s'),
    clip('propagation', 'Change one setting, everything downstream follows', 'Nodes and wires keep the whole chain current.', '26s'),
    clip('promo-pack', 'Promo pack from one composition', 'Every store and operator size from the same key art.', '31s'),
    clip('spine-svg-export', 'Spine rig to animated SVG', 'Animated banners from the rigs your animators made.', '22s'),
    clip('template-browser', 'Packaging template browser', 'Finished art lands where the placeholder was.', '29s'),
]) + '</div></section>\n'

ROLES = '''<section class="roles" id="roles"><div class="mono eb">Parallel work</div><h2 data-split>Everyone works in their own part. At the same time.</h2><p class="lead rv">Producers, art directors, artists and engineers share one project and one live state. Each person sees the part of the platform that is theirs. Nobody waits for a hand-off, and nothing ships without an approval.</p>
<div class="rgrid">
<div class="rc rv"><span class="mono">Producer</span><h3>Runs the game</h3><p>Plans, tracks and runs the variations. No artist needed for a variant.</p><ul><li>Roadmaps and project tracking</li><li>Guided reskins from your published pipeline</li><li>Brief, GDD and paytable next to the assets</li></ul><div class="mini"><span class="pill"><i></i>Seasonal reskins · 4 of 6</span><span class="pill w"><i></i>Waiting for approval</span></div></div>
<div class="rc rv"><span class="mono">Art director</span><h3>Decides the look</h3><p>Every generation is proposed. You approve it or ask for another.</p><ul><li>Approve, comment, regenerate</li><li>Every version kept, one click back</li><li>Decides what the guided form can touch</li></ul><div class="mini"><span class="pill"><i></i>Approved · symbols</span><span class="pill w"><i></i>Change requested</span></div></div>
<div class="rc rv"><span class="mono">Artist and animator</span><h3>Makes the game</h3><p>Works on the canvas and in Animation Studio. Not on re-dressing the same rig.</p><ul><li>Nodes for image, cut out, enhance, 3D</li><li>Rigs once, skins forever</li><li>Layered PSD when an artist takes over</li></ul><div class="mini"><span class="pill"><i></i>Rig · 12 symbols</span><span class="pill"><i></i>Live with the team</span></div></div>
<div class="rc rv"><span class="mono">Engineer</span><h3>Integrates once</h3><p>Picks up the package where the work already is. No re-wiring.</p><ul><li>Atlases, manifests, Spine data</li><li>Git pull, API and a playable build link</li><li>Unity plugin in development</li></ul><div class="mini"><span class="pill"><i></i>Package ready</span><span class="pill"><i></i>Build at a link</span></div></div>
</div>
<div class="sync rv"><div class="mono" style="color:var(--acc)">One project · one live state</div>
<div class="row"><span>Producer</span><div class="tk"><i style="left:0;width:34%"></i><i style="left:58%;width:26%"></i></div></div>
<div class="row"><span>Art director</span><div class="tk"><i style="left:18%;width:30%"></i><i style="left:66%;width:22%"></i></div></div>
<div class="row"><span>Artist · animator</span><div class="tk"><i style="left:6%;width:52%"></i></div></div>
<div class="row"><span>Engineer</span><div class="tk"><i style="left:30%;width:62%"></i></div></div>
<p>Work overlaps instead of queueing. That is where the weeks go.</p></div></section>
'''

TMPL = '''<section class="tmpl" id="template"><div><div class="mono eb">Once a game exists, it becomes the template</div><h2 data-split>Producers run the reskins. Artists keep making games.</h2><p class="lead rv">The pipeline that built your game is published. A partner exclusive, a seasonal edition or a market variant then runs as a guided form: pick, approve, build. Your art director's decisions are already baked in.</p>
<ul><li class="rv"><b>You decide what the form can touch.</b> Which steps exist, which assets are offered, what stays fixed.</li><li class="rv"><b>Partners run their own variants</b> without ever seeing your pipeline.</li><li class="rv"><b>Live-ops editions, sequels, full reskins.</b> Every title on the pipeline makes the next one cheaper.</li></ul></div>
<div class="form rv" id="form"><div class="h mono"><span>Guided reskin</span><span>~10 min</span></div>
<div class="fs ok"><i>✓</i><b>Pick the template game</b><em>Jade Tide</em></div><div class="fs ok"><i>✓</i><b>Choose the theme</b><em>Ember Forge</em></div><div class="fs on"><i>3</i><b>Pick the symbol set</b><em>6 offered</em></div><div class="fs"><i>4</i><b>Approve the key art</b><em>art director</em></div><div class="fs"><i>…</i><b>Promo sizes and locales</b><em>to spec</em></div><div class="fs"><i>8</i><b>Build</b><em>playable link</em></div></div></section>
'''

CMP = '''<section class="cmp" id="compare"><div class="mono eb">Why not a generator</div><h2 data-split>Generators stop at a picture. This stops at a build.</h2><p class="lead rv">AI is one capability inside the platform. It is not the point of it.</p>
<div class="ct rv"><div class="cr hd"><div></div><div>Image and video generators</div><div>Template reskin tools</div><div>ToonStudio</div></div>
<div class="cr"><div>Starts from</div><div>A prompt and a style model</div><div>Their templates, their locked look</div><div>Your references, your Spine rigs, your engine</div></div>
<div class="cr"><div>Ends with</div><div>A folder of PNGs and clips</div><div>An asset pack and documents</div><div>An engine-ready package and a playable build</div></div>
<div class="cr"><div>Consistency</div><div>Per image, per prompt</div><div>Locked to what the template allows</div><div>One look across every symbol, skin and banner</div></div>
<div class="cr"><div>Animation</div><div>None. Flat images</div><div>File names for your animator</div><div>Your rigs reskinned, stills match by construction</div></div>
<div class="cr"><div>Marketing pack</div><div>Batches of ad creatives</div><div>A pack, once</div><div>Every size, current whenever key art changes</div></div>
<div class="cr"><div>The game</div><div>Yours to assemble afterwards</div><div>Theirs, with your art on it</div><div>Yours, end to end</div></div></div></section>
'''

# apply
s = s.replace('</style></head>', CSS + '</style></head>', 1)
s = s.replace('<section class="pin pain"', STATS + '<section class="pin pain"', 1)
s = s.replace('<section class="pin anim"', GAL + '<section class="pin anim"', 1)
s = s.replace('<section class="team" id="team">', ROLES + '<section class="team" id="team">', 1)
s = s.replace('<section class="pin promo"', TMPL.replace('class="tmpl"', 'class="tmpl"') + '<section class="pin promo"', 1) if False else s
# template block after reskin, before promo
s = s.replace('<section class="pin promo" id="promo">', TMPL + '<section class="pin promo" id="promo">', 1)
s = s.replace('<section class="own" id="own">', CMP + '<section class="own" id="own">', 1)
# promo legend for clarity
s = s.replace('<div class="pl">', '<div class="legend"><span>App stores</span><span>Operator lobbies</span><span>Social</span><span>Animated SVG</span></div><div class="pl">', 1)
s = s.replace('Background, character and logo feed every size: store tiles, lobby banners, icons, stories. Change the key art and every size follows.', 'Three sources: background, character, logo. One click turns them into every store tile, lobby banner, icon and story, named and sized to each spec sheet. Change the key art on Monday and every channel is current before stand-up.')
# nav
s = s.replace('<a href="#team">Team</a>', '<a href="#roles">Roles</a><a href="#compare">Why us</a>', 1)
# formats
s = s.replace('<span>Spine</span><span>Atlases</span><span>Sprite sheets</span><span>Layered PSD</span><span>Locales</span><span>HTML5 build at a link</span><span>API</span>', '<span>Spine</span><span>Atlases</span><span>Sprite sheets</span><span>Animated SVG</span><span>Photoshop PSD</span><span>Locales</span><span>HTML5 build at a link</span><span>Git</span><span>API</span>')
# extra FAQ
faq_add = '''<details class="rv"><summary>What does "game-ready" mean here?</summary><p>Not a folder of images. The package your engine reads (atlases, manifests, Spine data), a playable web build at a URL, layered PSDs when an artist wants to take over, and marketing sizes to spec.</p></details>
<details class="rv"><summary>Can we change one part of an asset without redoing the rest?</summary><p>Yes. A pose, a weapon, a colour treatment or a single symbol, with everything else left as approved. Every version is kept, so an abandoned direction is a click away.</p></details>
<details class="rv"><summary>How much clean-up is left for artists?</summary><p>Less every month, but not none. Transparency, edge clean-up, upscaling and layered exports are part of the pipeline. Final polish on hero art stays an artist's call.</p></details>
'''
s = s.replace('<details class="rv"><summary>Can we try it', faq_add + '<details class="rv"><summary>Can we try it', 1)
# JS
JS = r'''
document.querySelectorAll('.stats b').forEach(b=>{const t=b.textContent;if(/^\d+×$/.test(t)){const n=parseInt(t),o={v:1};ScrollTrigger.create({trigger:b,start:'top 88%',once:true,onEnter:()=>gsap.to(o,{v:n,duration:1.4,ease:'power2.out',onUpdate:()=>b.textContent=Math.round(o.v)+'×'})})}});
{const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(!v.src&&v.dataset.src)v.src=v.dataset.src;v.play&&v.play().catch(()=>{})}else v.pause&&v.pause()}),{threshold:.35});document.querySelectorAll('.clip video').forEach(v=>io.observe(v))}
{const st=document.querySelectorAll('#form .fs');if(st.length){const tl=gsap.timeline({repeat:-1,repeatDelay:1.2,scrollTrigger:{trigger:'#form',start:'top 80%',toggleActions:'play pause resume pause'}});
st.forEach((e,i)=>{tl.add(()=>{st.forEach((x,k)=>{x.classList.toggle('ok',k<i);x.classList.toggle('on',k===i)})},i*1.1)});tl.add(()=>st.forEach(x=>{x.classList.remove('on');x.classList.add('ok')}),st.length*1.1+.4).to({},{duration:1.4})}}
gsap.utils.toArray('.sync .tk i').forEach((el,i)=>gsap.from(el,{scaleX:0,transformOrigin:'0 50%',duration:1.2,delay:i*.12,ease:'power3.out',scrollTrigger:{trigger:'.sync',start:'top 85%'}}));
'''
s = s.replace("const _q=new URLSearchParams", JS + "const _q=new URLSearchParams", 1)
open(d + '/index.html', 'w').write(s)
print(len(s))
