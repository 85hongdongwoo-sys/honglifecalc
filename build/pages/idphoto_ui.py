"""Shared markup/CSS for ID-photo pages that use /assets/tools/idphoto/idphoto.js
(used by id_pas_foto.py and jp_shomei_shashin.py)."""
import html
import json

ENGINE = '/assets/tools/idphoto/idphoto.js?v=5'

CSS = '''<style id="idp-css">
.app.idp-app{display:block}
.hero h1,.help h2,.help h3,.help .tbl,.hl-ans,.hl-toc{font-variant-ligatures:no-contextual;font-feature-settings:"calt" 0}
.idp h2{margin:0 0 6px}
.idp .idp-priv{margin:0 0 12px;font-size:14px;color:var(--muted,#5B6780);background:var(--soft,#EEF3FC);border-radius:10px;padding:8px 11px}
.idp-drop{display:flex;flex-direction:column;gap:4px;align-items:center;justify-content:center;text-align:center;min-height:120px;padding:18px;border:2px dashed var(--line,#DCE2EC);border-radius:14px;cursor:pointer;background:var(--paper,#fff)}
.idp-drop b{font-size:16px}.idp-drop span{font-size:13px;color:var(--muted,#5B6780)}
.idp-drop:hover,.idp-drop.on,.idp-drop:focus-visible{border-color:var(--accent,#1F5FD1);outline:none;background:var(--soft,#EEF3FC)}
.idp-stat{min-height:1.2em;margin:8px 2px 0;font-size:14px}
.idp-prog{height:6px;border-radius:6px;background:var(--line,#DCE2EC);overflow:hidden;margin:6px 0}
.idp-prog i{display:block;height:100%;width:40%;background:var(--accent,#1F5FD1);animation:idpbar 1.2s ease-in-out infinite}
@keyframes idpbar{0%{transform:translateX(-100%)}100%{transform:translateX(260%)}}
.idp-work{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,380px);gap:16px;margin-top:12px;align-items:start}
.idp-work[hidden],.idp-row3[hidden],.idp [hidden]{display:none}
.idp-ctl{min-width:0}.idp-ctl .f{display:block;margin:0 0 10px}.idp-ctl .f>span{display:block;font-weight:600;font-size:14px;margin-bottom:4px}
.idp-ctl select,.idp-ctl input[type=number]{width:100%;max-width:100%;box-sizing:border-box}
.idp-ctl input[type=range]{width:100%}
.idp-row2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
.idp-row3{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1fr) minmax(0,1fr);gap:8px;margin:0 0 10px}
.idp-sw{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.idp-sw button{width:40px;height:34px;border-radius:9px;border:1px solid var(--line,#DCE2EC);cursor:pointer;padding:0;font:inherit;font-size:11px;line-height:1.1}
.idp-sw button[aria-pressed=true]{outline:3px solid var(--accent,#1F5FD1);outline-offset:2px}
.idp-sw button.org{width:auto;padding:0 10px;background:var(--paper,#fff);color:inherit}
.idp-sw input[type=color]{width:40px;height:34px;padding:0;border:0;background:none}
.idp-ctl small{display:block;color:var(--muted,#5B6780);font-size:12.5px;margin-top:4px}
.idp-info{font-size:14px;margin:4px 0;font-family:var(--mono,monospace)}
.idp-warn{font-size:14px;color:#9A3412;background:#FFF4E5;border:1px solid #F5D0A9;border-radius:10px;padding:8px 10px;margin:6px 0}
.idp-btns{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.idp-b{font:inherit;font-weight:700;font-size:15px;border-radius:11px;padding:11px 16px;border:1px solid var(--accent,#1F5FD1);background:var(--accent,#1F5FD1);color:#fff;cursor:pointer;max-width:100%}
.idp-b.alt{background:var(--paper,#fff);color:var(--accent,#1F5FD1)}
.idp-b:disabled{opacity:.6;cursor:wait}
.idp-sheet{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:end;margin-top:6px}
.idp-sheet .f{margin:0}
.idp-lay{font-size:13.5px;color:var(--muted,#5B6780);margin:6px 0 0}
.idp-stage{text-align:center;min-width:0}
.idp-stage canvas{max-width:100%;touch-action:none;cursor:grab;border-radius:4px;box-shadow:0 2px 10px rgba(0,0,0,.22);background:#fff}
.idp-stage small{display:block;margin-top:8px;font-size:12.5px;color:var(--muted,#5B6780)}
@media(max-width:760px){.idp-work{grid-template-columns:minmax(0,1fr)}.idp-stage{order:-1}}
</style>'''


def esc(s):
    return html.escape(s, quote=True)


def markup(L, presets, colors, sheets, default_spec, default_sheet):
    """L = dict of UI labels (page language). presets: list of dicts with id,label,w,h,head,top,bg,soft.
    colors: list of (id, hex, name). sheets: list of dicts id,label,name,w,h,m,pdf."""
    opts = ''.join(f'<option value="{p["id"]}"{" selected" if p["id"] == default_spec else ""}>{esc(p["label"])}</option>' for p in presets)
    opts += f'<option value="custom">{esc(L["custom"])}</option>'
    sw = f'<button type="button" class="org" data-c="" aria-pressed="true">{esc(L["orig"])}</button>'
    sw += ''.join(f'<button type="button" data-c="{h}" style="background:{h}" title="{esc(n)}" aria-label="{esc(n)}" aria-pressed="false"></button>' for _, h, n in colors)
    sw += f'<input type="color" id="idp-pick" value="#d8e6f3" aria-label="{esc(L["pick"])}">'
    shopts = ''.join(f'<option value="{s["id"]}"{" selected" if s["id"] == default_sheet else ""}>{esc(s["label"])}</option>' for s in sheets)
    kb = ''.join(f'<option value="{v}">{esc(t)}</option>' for v, t in L['kbopts'])
    return f'''<div class="card idp" id="idp-app">
<h2 id="{L.get("anchor", "alat")}">{L["h2"]}</h2>
<p class="idp-priv">{L["priv"]}</p>
<div class="idp-drop" id="idp-drop" role="button" tabindex="0" aria-controls="idp-file"><b>{L["drop"]}</b><span>{L["dropsub"]}</span></div>
<input type="file" id="idp-file" accept="image/*" hidden>
<p class="idp-stat" id="idp-stat" aria-live="polite"></p><div class="idp-prog" id="idp-prog" hidden><i></i></div>
<div class="idp-work" id="idp-work" hidden><div class="idp-ctl">
<label class="f"><span>{L["size"]}</span><select id="idp-spec">{opts}</select></label>
<div class="idp-row3" id="idp-cust" hidden><label class="f"><span>{L["unit"]}</span><select id="idp-cu"><option value="mm">mm</option><option value="px">{L["px"]}</option></select></label><label class="f"><span>{L["cw"]}</span><input id="idp-cw" type="number" inputmode="decimal" value="30"></label><label class="f"><span>{L["ch"]}</span><input id="idp-ch" type="number" inputmode="decimal" value="40"></label></div>
<label class="f"><span>{L["zoom"]}</span><input id="idp-zoom" type="range" min="100" max="400" value="100"></label>
<div class="idp-row2"><label class="f"><span>{L["rot"]} <b id="idp-rv">0°</b></span><input id="idp-rot" type="range" min="-15" max="15" step="0.5" value="0"></label><label class="f"><span>{L["br"]}</span><input id="idp-br" type="range" min="80" max="130" value="100"></label></div>
<div class="f"><span>{L["bg"]}</span><div class="idp-sw" id="idp-sw">{sw}</div><small id="idp-bgnow"></small><small>{L["bghelp"]}</small></div>
<div id="idp-bgtools" hidden><label class="f"><span>{L["edge"]} <b id="idp-ev">0</b></span><input id="idp-edge" type="range" min="-10" max="10" value="0"><small>{L["edgehelp"]}</small></label></div>
<div class="idp-row2"><label class="f"><span>{L["dpi"]}</span><select id="idp-dpi"><option value="300" selected>300 dpi</option><option value="350">350 dpi</option><option value="600">600 dpi</option></select></label><label class="f"><span>{L["kb"]}</span><select id="idp-kb">{kb}</select></label></div>
<p class="idp-info" id="idp-info"></p><p class="idp-warn" id="idp-warn" role="status" hidden></p>
<div class="idp-btns"><button class="idp-b" id="idp-one" type="button">{L["one"]}</button></div>
<div class="idp-sheet"><label class="f"><span>{L["sheet"]}</span><select id="idp-sheet">{shopts}</select></label><button class="idp-b alt" id="idp-print" type="button">{L["print"]}</button></div>
<p class="idp-lay" id="idp-lay"></p>
</div><div class="idp-stage"><canvas id="idp-cv" tabindex="0" role="img" aria-label="{esc(L["cvlabel"])}"></canvas><small>{L["hint"]}</small></div></div>
</div>'''


def conf_script(presets, colors, sheets, T, fname, key, tag_mm=False):
    conf = {
        'presets': [{k: p[k] for k in ('id', 'w', 'h', 'head', 'top', 'bg', 'soft', 'ok') if k in p} for p in presets],
        'colors': [{'id': i, 'hex': h, 'name': n} for i, h, n in colors],
        'sheets': [{k: s[k] for k in ('id', 'name', 'w', 'h', 'm', 'pdf') if k in s} for s in sheets],
        'T': T, 'fname': fname, 'key': key, 'tagMm': tag_mm,
    }
    return ('<script>window.IDP_CONF=' + json.dumps(conf, ensure_ascii=False) + ';</script>'
            f'<script src="{ENGINE}" defer></script>')
