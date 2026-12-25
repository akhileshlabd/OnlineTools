import re
import sqlite3
from flask import Blueprint, render_template, request, redirect, url_for, abort

blogs_bp = Blueprint('blogs', __name__, url_prefix='/blog')

def get_db_connection():
    conn = sqlite3.connect('blogs.db')
    conn.row_factory = sqlite3.Row
    return conn

@blogs_bp.route('/', methods=['GET'])
def index():
    raw_page = request.args.get('page')
    if raw_page is not None:
        try:
            p_val = int(raw_page)
            if p_val <= 1:
                return redirect('/blog/', code=301)
        except (ValueError, TypeError):
            return redirect('/blog/', code=301)
        page = p_val
    else:
        page = 1

    per_page = 12
    
    conn = get_db_connection()
    c = conn.cursor()
    
    # Get total count
    c.execute("SELECT COUNT(*) as count FROM blogs WHERE is_hidden = 0")
    total_blogs = c.fetchone()['count']
    total_pages = max(1, (total_blogs + per_page - 1) // per_page)
    
    if raw_page is not None and page > total_pages:
        conn.close()
        return redirect(f'/blog/?page={total_pages}' if total_pages > 1 else '/blog/', code=301)

    offset = (page - 1) * per_page
    
    # Get paginated blogs
    c.execute("SELECT * FROM blogs WHERE is_hidden = 0 ORDER BY created_at DESC LIMIT ? OFFSET ?", (per_page, offset))
    blogs = c.fetchall()
    conn.close()
    
    return render_template('blog_hub.html', blogs=blogs, page=page, total_pages=total_pages)

RETIRED_BLOG_SLUGS = {
    'how-to-remove-pdf-owner-passwords-safely-for-editing-printing',
    'rise-of-local-ai-2026-offline-web-apps-smartphones',
    'master-your-digital-workflow-free-qube-tools',
    'the-iphone-18-price-hike-is-the-new-tech-actually-worth-the-cost',
    'the-great-ai-pivot-why-tech-giants-are-abandoning-the-cloud-for-on-device-processing',
    'breaking-u-s-judge-blocks-trump-limits-on-visas-for-foreign-students-journalists',
    'how-to-resize-images-free-online-in-2026-fast-secure',
    'how-to-convert-images-free-online-in-2026-fast-secure',
    'how-to-remove-image-background-free-online-in-2026-fast-secure',
    'how-to-create-passport-photos-free-online-in-2026-fast-secure',
    'how-to-blur-images-free-online-in-2026-fast-secure',
    'how-to-generate-qr-codes-free-online-in-2026-fast-secure',
    'how-to-calculate-emi-free-online-in-2026-fast-secure',
    'how-to-format-json-free-online-in-2026-fast-secure',
    'mastering-javascript-2026-in-browser-playground-guide',
    'how-sip-returns-are-calculated-formula-real-examples',
    'how-to-format-validate-debug-json-safely-online',
}

@blogs_bp.route('/how-to-remove-pdf-owner-passwords-safely-for-editing-printing')
def redirect_removed_pdf_pw_blog():
    return redirect('/blog/', code=301)

@blogs_bp.route('/<slug>', methods=['GET', 'POST'])
def view_blog(slug):
    if slug in RETIRED_BLOG_SLUGS:
        return redirect('/blog/', code=301)
    if slug == 'how-to-remove-pdf-owner-passwords-safely-for-editing-printing':
        return redirect('/blog/', code=301)
    conn = get_db_connection()
    c = conn.cursor()
    
    # Check global settings
    c.execute("SELECT value FROM settings WHERE key = 'global_comments_enabled'")
    row = c.fetchone()
    global_comments = (row['value'] == '1') if row else True
    
    # Only fetch if not hidden
    c.execute("SELECT * FROM blogs WHERE slug = ? AND is_hidden = 0", (slug,))
    blog = c.fetchone()
    
    if not blog:
        conn.close()
        abort(404)
        
    comments_allowed = global_comments and bool(blog['comments_enabled'])
    
    if request.method == 'POST' and comments_allowed:
        content = request.form.get('content')
        author_name = request.form.get('author_name', 'Anonymous').strip()
        if not author_name:
            author_name = 'Anonymous'
            
        blog_id = request.form.get('blog_id')
        if content and blog_id:
            c.execute("INSERT INTO comments (blog_id, content, author_name) VALUES (?, ?, ?)", (blog_id, content, author_name))
            conn.commit()
        return redirect(url_for('blogs.view_blog', slug=slug))

    comments = []
    if comments_allowed:
        c.execute("SELECT * FROM comments WHERE blog_id = ? ORDER BY created_at DESC", (blog['id'],))
        comments = c.fetchall()
    
    # Fetch 3 related guides for editorial depth and internal linking
    c.execute("SELECT id, title, slug, created_at, image_path FROM blogs WHERE is_hidden = 0 AND slug != ? ORDER BY created_at DESC LIMIT 3", (slug,))
    related_blogs = c.fetchall()
    
    conn.close()

    plain_text = re.sub(r'<[^>]+>', ' ', blog['content'] or '')
    word_count = len(plain_text.split())
    read_time = max(1, round(word_count / 210))

    return render_template('blog_post.html', blog=blog, comments=comments, comments_allowed=comments_allowed, related_blogs=related_blogs, read_time=read_time)
