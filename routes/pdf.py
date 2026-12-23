from flask import Blueprint, render_template, request, send_file, jsonify, redirect, url_for
import io

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    from PyPDF2 import PdfReader, PdfWriter

pdf_bp = Blueprint('pdf', __name__, url_prefix='/pdf')

@pdf_bp.route('/pdf-merger', methods=['GET'])
def pdf_merger():
    return render_template('pdf_merger.html')

@pdf_bp.route('/pdf-splitter', methods=['GET'])
def pdf_splitter():
    return render_template('pdf_split.html')

@pdf_bp.route("/word-to-pdf", methods=["GET"])
def word_to_pdf():
    return render_template("word_to_pdf.html")

@pdf_bp.route("/excel-to-pdf", methods=["GET"])
def excel_to_pdf():
    return render_template("excel_to_pdf.html")

@pdf_bp.route('/image-to-pdf', methods=['GET'])
def image_to_pdf():  
    return render_template('image_to_pdf.html')

@pdf_bp.route('/lock-pdf', methods=['GET'])
def lock_pdf():
    return render_template('lock_pdf.html')

@pdf_bp.route('/compress-pdf', methods=['GET'])
def compress_pdf():
    return render_template('compress_pdf.html')

@pdf_bp.route('/pdf-to-jpg', methods=['GET'])
def pdf_to_jpg():
    return render_template('pdf_to_jpg.html')

@pdf_bp.route('/organize-pdf', methods=['GET'])
def organize_pdf():
    return render_template('organize_pdf.html')

@pdf_bp.route('/page-numbers', methods=['GET'])
def page_numbers():
    return render_template('page_numbers.html')

@pdf_bp.route('/sign-pdf', methods=['GET'])
def sign_pdf():
    return render_template('sign_pdf.html')

@pdf_bp.route('/redact-pdf', methods=['GET'])
def redact_pdf():
    return render_template('redact_pdf.html')

@pdf_bp.route('/crop-pdf', methods=['GET'])
def crop_pdf():
    return render_template('crop_pdf.html')

@pdf_bp.route('/metadata-scrubber', methods=['GET'])
def metadata_scrubber():
    return render_template('metadata_scrubber.html')

@pdf_bp.route('/compare-pdf', methods=['GET'])
def compare_pdf():
    return render_template('compare_pdf.html')

@pdf_bp.route('/edit-pdf', methods=['GET'])
def edit_pdf():
    return render_template('edit_pdf.html')

@pdf_bp.route('/pdf-to-text', methods=['GET'])
def pdf_to_text():
    return render_template('pdf_to_text.html')

@pdf_bp.route('/html-to-pdf', methods=['GET'])
def html_to_pdf():
    return render_template('html_to_pdf.html')

@pdf_bp.route('/flatten-pdf', methods=['GET'])
def flatten_pdf():
    return render_template('flatten_pdf.html')

@pdf_bp.route('/accessibility-checker', methods=['GET'])
def accessibility_checker():
    return render_template('accessibility_checker.html')

@pdf_bp.route('/pdf-to-ai-json', methods=['GET'])
def pdf_to_ai_json():
    return render_template('pdf_to_ai_json.html')

@pdf_bp.route('/bookmark-toc', methods=['GET'])
def bookmark_toc():
    return render_template('bookmark_toc.html')

@pdf_bp.route('/resume-builder', methods=['GET'])
def resume_builder():
    return render_template('resume_builder.html')

@pdf_bp.route('/pdf-to-word', methods=['GET'])
def pdf_to_word():
    return render_template('pdf_to_word.html')

@pdf_bp.route('/pdf-to-excel', methods=['GET'])
def pdf_to_excel():
    return render_template('pdf_to_excel.html')

@pdf_bp.route('/ppt-to-pdf', methods=['GET'])
def ppt_to_pdf():
    return render_template('ppt_to_pdf.html')

@pdf_bp.route('/ocr-pdf', methods=['GET'])
def ocr_pdf():
    return render_template('ocr_pdf.html')

@pdf_bp.route('/repair-pdf', methods=['GET'])
def repair_pdf():
    return render_template('repair_pdf.html')

@pdf_bp.route('/scan-to-pdf', methods=['GET'])
def scan_to_pdf():
    return render_template('scan_to_pdf.html')

@pdf_bp.route('/merge', methods=['GET'])
def alias_merge():
    return redirect(url_for('pdf.pdf_merger'), code=301)

@pdf_bp.route('/split', methods=['GET'])
def alias_split():
    return redirect(url_for('pdf.pdf_splitter'), code=301)

@pdf_bp.route('/lock', methods=['GET'])
def alias_lock():
    return redirect(url_for('pdf.lock_pdf'), code=301)

@pdf_bp.route('/unlock', methods=['GET'])
@pdf_bp.route('/unlock-pdf', methods=['GET'])
@pdf_bp.route('/api/unlock', methods=['GET', 'POST'])
def alias_unlock():
    return redirect('/pdf/lock-pdf', code=301)


PDF_TOOLS = {
    'rotate_pdf': {'id': 'rotate_pdf', 'type': 'pdf', 'name': 'Rotate PDF', 'desc': 'Rotate all pages by 90, 180, or 270 degrees.', 'icon': 'fa-sync', 'inputs': [{'name': 'angle', 'type': 'number', 'label': 'Angle (90, 180, 270)', 'min': 90, 'max': 270}]},
    'remove_page': {'id': 'remove_page', 'type': 'pdf', 'name': 'Remove Page', 'desc': 'Delete a specific page from your PDF.', 'icon': 'fa-trash-alt', 'inputs': [{'name': 'page_num', 'type': 'number', 'label': 'Page Number to Remove', 'min': 1}]},
    'add_blank': {'id': 'add_blank', 'type': 'pdf', 'name': 'Add Blank Page', 'desc': 'Add a blank page to the end of the document.', 'icon': 'fa-plus-square', 'inputs': []},
    'watermark': {'id': 'watermark', 'type': 'pdf', 'name': 'Add Watermark', 'desc': 'Add text or image watermark.', 'icon': 'fa-water', 'inputs': [{'name': 'watermark_text', 'type': 'text', 'label': 'Watermark Text'}]}
}

@pdf_bp.route('/pdf-tool/<tool_id>')
def dynamic_pdf_tool(tool_id):
    tool = PDF_TOOLS.get(tool_id)
    if not tool: return "Tool not found", 404
    return render_template('dynamic_tool.html', tool=tool)

@pdf_bp.route('/')
def pdf_hub():
    return render_template('hub_pdf.html', pdf_tools=PDF_TOOLS)
