"""Build the two-page downloadable resume from shared source data."""
from pathlib import Path
import json,html,re
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
D=Path(__file__).parent
DATA=json.loads((D/'resume_data.json').read_text())
fonts=Path('/usr/share/fonts/truetype/dejavu')
pdfmetrics.registerFont(TTFont('CV',str(fonts/'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('CV-Bold',str(fonts/'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('CV',normal='CV',bold='CV-Bold',italic='CV',boldItalic='CV-Bold')
ink=colors.HexColor('#17241e');muted=colors.HexColor('#526058');accent=colors.HexColor('#386944')
styles={
 'name':ParagraphStyle('name',fontName='CV-Bold',fontSize=28,leading=32,textColor=ink,spaceAfter=5),
 'role':ParagraphStyle('role',fontName='CV',fontSize=12,leading=17,textColor=accent,spaceAfter=7),
 'contacts':ParagraphStyle('contacts',fontName='CV',fontSize=8,leading=12,textColor=muted,spaceAfter=13),
 'body':ParagraphStyle('body',fontName='CV',fontSize=8.5,leading=12.4,textColor=ink,spaceAfter=5),
 'bullet':ParagraphStyle('bullet',fontName='CV',fontSize=8.3,leading=12,textColor=ink,leftIndent=10,firstLineIndent=-8,spaceAfter=4),
 'section':ParagraphStyle('section',fontName='CV-Bold',fontSize=10.5,leading=15,textColor=accent,spaceBefore=13,spaceAfter=9,keepWithNext=True),
 'job':ParagraphStyle('job',fontName='CV-Bold',fontSize=10,leading=14,textColor=ink,spaceBefore=9,spaceAfter=3,keepWithNext=True),
 'meta':ParagraphStyle('meta',fontName='CV',fontSize=7.6,leading=11,textColor=muted,spaceAfter=6,keepWithNext=True),
 'stat':ParagraphStyle('stat',fontName='CV-Bold',fontSize=18,leading=23,textColor=accent),
 'small':ParagraphStyle('small',fontName='CV',fontSize=7.5,leading=10.5,textColor=muted),
}
from resume_content import highlight
story=[]
def p(text,style='body',raw=False):return Paragraph(text if raw else html.escape(text),styles[style])
def add(text,style='body',raw=False):story.append(p(text,style,raw))
def job(e,project=False):
 add(e['name'],'job')
 add(e['meta']+(' · '+e['duration'] if e.get('duration') else ''),'meta')
 for text in e['paragraphs']:add('• '+highlight(text).replace('<strong>','<b>').replace('</strong>','</b>'),'bullet',True)
 if e.get('link'):
  add('<link href="https://pipelineoriginal-wq.github.io/'+e['link']+'.html" color="#386944">Смотреть кейс ↗</link>','small',True)
add('Сергей Осипов','name');add('Product Manager / Junior+','role')
add('Краснодар · sergey.osipov.diz@mail.ru · Telegram: @OsaDiz · +7 918 128-54-94','contacts')
add(highlight(DATA['intro']).replace('<strong>','<b>').replace('</strong>','</b>'),raw=True)
stats=Table([[p('5+ лет','stat'),p('1 год','stat'),p('4 месяца','stat')],[p('digital и маркетинг','small'),p('Digital Project Lead · Pipeline','small'),p('активная работа · AI-тьютор','small')]],colWidths=[170,170,170])
stats.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#eef3ed')),('TOPPADDING',(0,0),(-1,0),12),('BOTTOMPADDING',(0,1),(-1,1),12),('LEFTPADDING',(0,0),(-1,-1),12)]));story.extend([Spacer(1,9),stats])
add('ОПЫТ РАБОТЫ','section')
for e in DATA['jobs']:job(e)
add('Длительность указана по месяцам на декабрь 2026. Часть ролей выполнялась параллельно; пересекающиеся периоды не суммируются.','small')
story.append(PageBreak())
add('Продуктовые проекты','name');add('Discovery · MVP · Growth','role')
for e in DATA['projects']:job(e,True)
add('КЛЮЧЕВЫЕ КОМПЕТЕНЦИИ','section')
for skill in DATA['skills']:
 title,text=skill.split(': ',1);add('<b>'+html.escape(title)+':</b> '+html.escape(text),raw=True)
add('ОБРАЗОВАНИЕ И ЯЗЫКИ','section')
for text in DATA['education']:add(text)
def footer(c,doc):
 c.setStrokeColor(colors.HexColor('#dce4dd'));c.line(42,36,553,36)
 c.setFont('CV',7);c.setFillColor(muted);c.drawString(42,23,'Сергей Осипов / Product Manager · Декабрь 2026');c.drawRightString(553,23,str(doc.page))
doc=SimpleDocTemplate(str(D/'Sergey_Osipov_Resume.pdf'),pagesize=(595.28,841.89),leftMargin=42,rightMargin=42,topMargin=35,bottomMargin=48,title='Сергей Осипов - Product Manager',author='Сергей Осипов')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
