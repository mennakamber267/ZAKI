"""Bounded, authenticated document exports. Never execute supplied content."""
import io
import csv
import json
from xml.sax.saxutils import escape

FORMATS = {'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', 'pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation', 'pdf': 'application/pdf'}

FORMATS.update({k: FORMATS['docx'] for k in ('cv_classic', 'cv_modern')})

def build_export(kind, title, content):
    if kind not in FORMATS or not isinstance(title, str) or not isinstance(content, str):
        raise ValueError('Invalid export request.')
    title = title.strip() or 'ZAKI document'
    if len(title) > 160 or not content.strip() or len(content) > 24000 or any(ord(c)<32 and c not in '\n\r\t' for c in title+content):
        raise ValueError('Use a title of up to 160 characters and 1–24000 characters of text.')
    out = io.BytesIO()
    if kind in ('cv_classic', 'cv_modern'):
        from docx import Document
        from docx.shared import Pt, Inches, RGBColor
        try: data = json.loads(content)
        except (ValueError, TypeError): raise ValueError('Invalid CV data.') from None
        fields = ('contact', 'summary', 'experience', 'education', 'skills')
        if not isinstance(data, dict) or any(not isinstance(data.get(k), str) for k in fields):
            raise ValueError('Invalid CV fields.')
        if any(ord(c)<32 and c not in '\n\r\t' for k in fields for c in data[k]):
            raise ValueError('Invalid control characters.')
        d=Document(); sec=d.sections[0]; sec.top_margin=sec.bottom_margin=Inches(.7); sec.left_margin=sec.right_margin=Inches(.8)
        color=RGBColor.from_string('725537' if kind=='cv_modern' else '222222')
        normal=d.styles['Normal']; normal.font.name='Arial'; normal.font.size=Pt(11); normal.paragraph_format.space_after=Pt(4)
        h=d.add_heading(title,0); h.runs[0].font.color.rgb=color
        if data['contact'].strip(): d.add_paragraph(data['contact'])
        for k,label in [('summary','Professional summary'),('experience','Experience'),('education','Education'),('skills','Skills')]:
            if data[k].strip():
                h=d.add_heading(label,1); h.runs[0].font.color.rgb=color
                for line in data[k].splitlines():
                    if line.strip(): d.add_paragraph(line[2:],style='List Bullet') if line.startswith('- ') else d.add_paragraph(line)
        d.save(out)
    elif kind == 'docx':
        from docx import Document
        d = Document(); d.add_heading(title, 0)
        for line in content.splitlines():
            if line.startswith('## '): d.add_heading(line[3:], 1)
            else: d.add_paragraph(line)
        d.save(out)
    elif kind == 'xlsx':
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill
        from openpyxl.utils import get_column_letter
        w=Workbook(); s=w.active; s.title='Data'
        rows=list(csv.reader(io.StringIO(content), strict=True))
        if len(rows)>500 or any(len(row)>30 for row in rows): raise ValueError('Maximum 500 rows and 30 columns.')
        for row in rows:
            s.append(row)
            for cell in s[s.max_row]: cell.data_type='s' # literal text, no executable formulas
        for c in s[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='786143')
        s.freeze_panes='A2'
        for col in s.columns: s.column_dimensions[get_column_letter(col[0].column)].width=min(45,max(12,max(len(str(c.value or '')) for c in col)+2))
        w.save(out)
    elif kind == 'pptx':
        from pptx import Presentation
        from pptx.util import Pt
        p=Presentation(); slide=p.slides.add_slide(p.slide_layouts[0]); slide.shapes.title.text=title
        blocks=content.split('\n---\n')
        if len(blocks)>30: raise ValueError('Maximum 30 content slides.')
        for block in blocks:
            lines=block.strip().splitlines()
            if not lines: continue
            if len(lines)>9 or any(len(line)>200 for line in lines): raise ValueError('Use at most nine short lines per slide, separated by --- on its own line.')
            slide=p.slides.add_slide(p.slide_layouts[1]); slide.shapes.title.text=lines[0][:160]; tf=slide.placeholders[1].text_frame
            for i,line in enumerate(lines[1:]):
                para=tf.paragraphs[0] if i==0 else tf.add_paragraph(); para.text=line; para.font.size=Pt(20)
        p.save(out)
    else:
        # Built-in PDF font does not support Arabic/CJK shaping. Refuse rather than corrupt text.
        if any(ord(c)>255 for c in title+content): raise ValueError('PDF export currently supports Latin-1 text only. Choose Word for other scripts.')
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        styles=getSampleStyleSheet(); story=[Paragraph(escape(title),styles['Title'])]
        for line in content.splitlines():
            story.append(Paragraph(escape(line) or ' ',styles['BodyText'])); story.append(Spacer(1,5))
        SimpleDocTemplate(out).build(story)
    return out.getvalue()

def register_studio_exports(app, login_required):
    from flask import request, jsonify, send_file
    @app.post('/api/studio/export')
    @login_required
    def studio_export():
        if request.content_length is None or request.content_length>120000:
            return jsonify(error='Export request too large.'),413
        data=request.get_json(silent=True)
        if not isinstance(data,dict): return jsonify(error='Invalid export request.'),400
        kind=data.get('format')
        if not isinstance(kind,str) or kind not in FORMATS: return jsonify(error='Unsupported format.'),400
        try: content=build_export(kind,data.get('title',''),data.get('content',''))
        except (ValueError,csv.Error) as e: return jsonify(error=str(e)),400
        except ImportError: return jsonify(error='Export dependencies are not installed.'),503
        return send_file(io.BytesIO(content),mimetype=FORMATS[kind],as_attachment=True,download_name='ZAKI-export.'+('docx' if kind.startswith('cv_') else kind))
