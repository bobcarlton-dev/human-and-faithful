# "Practice of the week" strip on the home page. All the practices are in the HTML; site.js shows one per week.
import life
T = {'en': dict(k='Practice of the week', all='See all the practices', roots='Where it comes from', page='practices.html'),
     'es': dict(k='Práctica de la semana', all='Ver todas las prácticas', roots='De dónde viene', page='es-practices.html')}
def block(lang):
    c = T[lang]; P = life.PRA[lang]['items']
    items = ''.join(f'<div class="wk" data-i="{i}"{"" if i == 0 else " hidden"}>{life.pfig(life.SL[i],lang,cls="ph wkph")}<div class="wkt"><h2 id="wk-h{i}">{h}</h2><p class="wk-do">{do}</p><p class="wk-r"><span>{c["roots"]}</span> {r}</p></div></div>'
                    for i, (h, do, r) in enumerate(P))
    return (f'<section class="sec" id="weekly" aria-label="{c["k"]}">\n  <div class="wrap"><div class="wkbox"><span class="kicker">{c["k"]}</span>{items}'
            f'<a class="wk-all" href="{c["page"]}">{c["all"]} →</a></div></div>\n</section>')
