"""Resume content shared with the downloadable PDF."""
from pathlib import Path
import json,html,re
DATA=json.loads((Path(__file__).parent/'resume_data.json').read_text())
def highlight(text):
 text=html.escape(text)
 pattern=r'(?:Более 5 лет|до 7 клиентских проектов|28 заявок при плане 20|CPL 1 588 ₽|1 115 ₽|\(\+40%\)|\(-27%\)|\(-90%\)|с 20 до 2 минут|с рабочего дня до 1 часа|3-4 тыс\. строк|с 7 до 2-3 часов|с 3-4 до 1-1,5 дня|командой из 3 дизайнеров|28 глубинных интервью|6 количественных опросов|около 500 участников исследований|примерно за час|заключению сделки|призовое место|ожидаемый выпуск 2027)'
 return re.sub(pattern,lambda m:'<strong>'+m.group()+'</strong>',text)
def render_entry(e):
 meta=e['meta'].split(' · ',1)
 date=meta[0];role=meta[1] if len(meta)>1 else ''
 duration=f'<span class="cv-duration">{e["duration"]}</span>' if e.get('duration') else ''
 link=f'<a class="cv-case" href="/{e["link"]}.html">Смотреть кейс</a>' if e.get('link') else ''
 return f'<article class="cv-entry"><div class="cv-entry-top"><div><h3>{e["name"]}</h3><p class="cv-role">{role}</p></div><div class="cv-date"><span>{date}</span>{duration}</div></div><ul>'+''.join('<li>'+highlight(p)+'</li>' for p in e['paragraphs'])+'</ul>'+link+'</article>'
RESUME_HTML='''<section class="resume-heading cv-heading"><span class="eyebrow">РЕЗЮМЕ · ОБНОВЛЕНО В ДЕКАБРЕ 2026</span><h1>Сергей Осипов<span>.</span></h1><div class="resume-sub"><p>Product Manager <span class="cv-level">Junior+</span></p><a class="button primary cv-download" href="/Sergey_Osipov_Resume.pdf?v=20261208-design" download>Скачать резюме в PDF</a></div><div class="resume-contacts"><span>Краснодар</span><a href="https://t.me/OsaDiz">Telegram · @OsaDiz</a><a href="mailto:sergey.osipov.diz@mail.ru">sergey.osipov.diz@mail.ru</a><a href="tel:+79181285494">+7 918 128-54-94</a></div></section><div class="cv-summary"><div><strong>5+ лет</strong><span>в digital и маркетинге</span></div><div><strong>1 год</strong><span>руководства digital-проектами в Pipeline</span></div><div><strong>4 месяца</strong><span>активной работы над AI-тьютором</span></div></div><div class="resume-body cv-body">'''
RESUME_HTML+='<section><span class="eyebrow">ПРОФИЛЬ</span><h2>От бизнес-задачи к проверенному решению</h2><p>'+highlight(DATA['intro'])+'</p></section>'
RESUME_HTML+='<section><span class="eyebrow">ПРАКТИКА И РЕЗУЛЬТАТЫ</span><h2>Опыт работы</h2>'+''.join(render_entry(e) for e in DATA['jobs'])+'<p class="cv-note">Длительность указана по месяцам на декабрь 2026. Часть ролей выполнялась параллельно; пересекающиеся периоды не суммируются.</p></section>'
RESUME_HTML+='<section><span class="eyebrow">DISCOVERY · MVP · GROWTH</span><h2>Продуктовые проекты</h2>'+''.join(render_entry(e) for e in DATA['projects'])+'</section>'
RESUME_HTML+='<section><h2>Ключевые компетенции</h2><div class="cv-skill-grid">'
for skill in DATA['skills']:
 title,text=skill.split(': ',1)
 RESUME_HTML+=f'<div class="cv-skill"><h3>{title}</h3><p>{highlight(text)}</p></div>'
RESUME_HTML+='</div></section><section><h2>Образование и языки</h2>'
for p in DATA['education']:RESUME_HTML+='<p>'+highlight(p)+'</p>'
RESUME_HTML+='</section></div>'
