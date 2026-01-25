"""
File Organizer Web App
Project by: Shakti Vardhan Singh
Created as part of Flask learning journey
A simple web app to organize uploaded files into categorized folders in a ZIP
"""

import os
import json
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

# Initialize Flask app
app = Flask(__name__)

# Configuration - ab sirf metadata ke liye
app.config['MAX_CONTENT_LENGTH'] = 1 * 1024 * 1024  # 1MB (sirf metadata/file info ke liye)

# File categories structure (frontend me bhi use hoga)
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
    "Music": [".mp3", ".wav", ".aac", ".flac", ".m4a"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c"],
    "Executables": [".exe", ".msi", ".dmg", ".pkg"],
}

def find_file_category(filename):
    """
    Figure out which category a file belongs to
    Returns the category name or "Others" if no match found
    """
    file_ext = os.path.splitext(filename)[1].lower()
    
    for category_name, extensions_list in FILE_CATEGORIES.items():
        if file_ext in extensions_list:
            return category_name
    
    return "Others"

# ============ ERROR HANDLERS ============

@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file size exceeding limit"""
    return jsonify({
        'success': False,
        'error': 'file_too_large',
        'message': 'Uploaded file(s) exceed the size limit.',
        'code': 413
    }), 413

@app.errorhandler(400)
def bad_request(error):
    """Handle bad requests"""
    return jsonify({
        'success': False,
        'error': 'bad_request',
        'message': 'Invalid request.',
        'code': 400
    }), 400

@app.errorhandler(500)
def internal_server_error(error):
    """Handle internal server errors"""
    return jsonify({
        'success': False,
        'error': 'server_error',
        'message': 'Something went wrong on our side. Please try again later.',
        'code': 500
    }), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'not_found',
        'message': 'The page you are looking for does not exist.',
        'code': 404
    }), 404

# ============ ROUTES ============

@app.route('/')
def index():
    """Main page - simple welcome page"""
    return render_template('index.html')

@app.route('/organize')
def organize():
    """Page where users can upload files"""
    # Categories ko frontend me bhejna
    return render_template('organize.html', categories=FILE_CATEGORIES)

@app.route('/api/file-info', methods=['POST'])
def get_file_info():
    """
    Get file information and categorization without uploading actual files
    Returns JSON with file metadata and organization structure
    """
    try:
        if 'files' not in request.files:
            return jsonify({
                'success': False,
                'error': 'no_files',
                'message': 'Please select at least one file to organize.',
                'code': 400
            }), 400
        
        uploaded_files = request.files.getlist('files')
        
        if not uploaded_files or uploaded_files[0].filename == '':
            return jsonify({
                'success': False,
                'error': 'no_files',
                'message': 'Please select at least one file to organize.',
                'code': 400
            }), 400
        
        # File metadata collect karna
        files_info = []
        total_size = 0
        max_file_size = 100 * 1024 * 1024  # 100MB per file
        
        for file_obj in uploaded_files:
            if file_obj and file_obj.filename:
                # File size check
                file_obj.seek(0, 2)
                file_size = file_obj.tell()
                file_obj.seek(0)
                
                # Check individual file size
                if file_size > max_file_size:
                    return jsonify({
                        'success': False,
                        'error': 'file_too_large',
                        'message': f"File '{secure_filename(file_obj.filename)}' exceeds 100MB limit.",
                        'filename': secure_filename(file_obj.filename),
                        'code': 413
                    }), 413
                
                # File info collect karo
                filename = secure_filename(file_obj.filename)
                category = find_file_category(filename)
                
                file_info = {
                    'name': filename,
                    'size': file_size,
                    'size_mb': round(file_size / (1024 * 1024), 2),
                    'type': file_obj.content_type,
                    'category': category,
                    'extension': os.path.splitext(filename)[1].lower()
                }
                
                files_info.append(file_info)
                total_size += file_size
        
        # Total size check
        total_size_mb = total_size / (1024 * 1024)
        if total_size > (500 * 1024 * 1024):  # 500MB total limit
            return jsonify({
                'success': False,
                'error': 'total_size_too_large',
                'message': f'Total size ({total_size_mb:.2f} MB) exceeds 500MB limit.',
                'total_size_mb': total_size_mb,
                'code': 413
            }), 413
        
        # Organization structure generate karo
        organization_structure = {}
        for file_info in files_info:
            category = file_info['category']
            if category not in organization_structure:
                organization_structure[category] = []
            organization_structure[category].append(file_info)
        
        # Response with all info
        response_data = {
            'success': True,
            'files': files_info,
            'total_files': len(files_info),
            'total_size': total_size,
            'total_size_mb': round(total_size_mb, 2),
            'organization_structure': organization_structure,
            'categories': list(organization_structure.keys())
        }
        
        return jsonify(response_data)
        
    except Exception as error:
        error_msg = str(error)
        print(f"⚠️ Error getting file info: {error_msg}")
        
        if 'request entity too large' in error_msg.lower() or '413' in error_msg:
            return jsonify({
                'success': False,
                'error': 'file_too_large',
                'message': 'File(s) too large. Please select smaller files.',
                'code': 413
            }), 413
            
        return jsonify({
            'success': False,
            'error': 'server_error',
            'message': f"Error processing files: {error_msg}",
            'code': 500
        }), 500

@app.route('/api/get-categories')
def get_categories():
    """API endpoint to get file categories"""
    return jsonify({
        'success': True,
        'categories': FILE_CATEGORIES
    })

@app.route('/api/health')
def api_health_check():
    """Simple API endpoint to check if app is running"""
    return jsonify({
        'status': 'working', 
        'message': 'File Organizer is up and running!',
        'client_side_processing': True
    })

# Main entry point - runs the Flask development server
if __name__ == '__main__':
    print("Starting File Organizer app with Client-Side Processing...")
    print("Visit http://localhost:5000 in your browser")
    app.run(host="0.0.0.0", port=5000, debug=True)