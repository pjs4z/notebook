#!/usr/bin/env python3
import os
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import re

# Define source directory
SOURCE_DIR = Path('/Users/pablo/Code/notebook/sources')
OUTPUT_FILE = Path('/Users/pablo/Code/notebook/sources/Knowledge_Reference_Index.xlsx')

# Tag mappings for different categories
TAG_MAPPINGS = {
    'ai-engineering': ['AI', 'prompt-engineering', 'AI-systems', 'LLM'],
    'art': ['aesthetics', 'philosophy', 'art-theory', 'design'],
    'business-marketing': ['marketing', 'business', 'psychology', 'influence'],
    'design-ux': ['design', 'UX', 'user-experience', 'brand'],
    'existentialism': ['philosophy', 'existentialism', 'identity', 'self'],
    'knowledge': ['epistemology', 'knowledge-representation', 'cognition', 'reasoning'],
    'knowledge-graphs': ['knowledge-graphs', 'semantic', 'ontology', 'AI'],
    'linguistics': ['linguistics', 'language', 'semantics', 'philosophy'],
    'literature': ['literature', 'fiction', 'biography', 'classics'],
    'neuroscience': ['neuroscience', 'psychology', 'behavior', 'cognition'],
    'nutrition': ['nutrition', 'health', 'diet', 'ADHD'],
    'ontology': ['ontology', 'knowledge-representation', 'semantic', 'AI'],
    'personal-development': ['self-help', 'psychology', 'motivation', 'mindset'],
    'productivity': ['productivity', 'management', 'business', 'self-help'],
}

def extract_title_from_file(file_path):
    """Extract title from file by reading first few lines"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read(500)  # Read first 500 chars
            
            # Look for markdown heading
            lines = content.split('\n')
            for line in lines:
                if line.startswith('#'):
                    # Remove markdown formatting
                    title = re.sub(r'^#+\s*', '', line).strip()
                    if title:
                        return title
            
            # If no markdown heading, use filename
            name = file_path.stem
            # Clean up filename
            name = re.sub(r'[-_]', ' ', name).title()
            return name
    except Exception as e:
        return file_path.stem

def determine_content_type(file_path, file_ext):
    """Determine the type of content"""
    if file_ext == '.pdf':
        return 'Book'  # PDFs are typically books
    elif file_ext == '.json':
        return 'Schema/Data'
    else:  # .md files
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read(1000)
                # Simple heuristics
                if 'research' in content.lower() or 'study' in content.lower():
                    return 'Research Paper'
                elif 'framework' in content.lower() or 'guide' in content.lower():
                    return 'Guide/Framework'
                elif 'notes' in content.lower() or 'summary' in content.lower():
                    return 'Notes'
                else:
                    # Check filename for hints
                    if 'guide' in file_path.name.lower() or 'how' in file_path.name.lower():
                        return 'Guide'
                    elif 'summary' in file_path.name.lower():
                        return 'Book'
                    else:
                        return 'Reference Article'
        except:
            return 'Reference Article'

def get_tags_for_file(category, file_path):
    """Get appropriate tags for a file"""
    base_tags = TAG_MAPPINGS.get(category, [category])
    
    # Add additional tags based on filename
    name_lower = file_path.name.lower()
    additional_tags = []
    
    if any(word in name_lower for word in ['prompt', 'engineering', 'llm']):
        additional_tags.extend(['prompt-engineering', 'AI'])
    if any(word in name_lower for word in ['knowledge', 'graph', 'ontology']):
        additional_tags.extend(['knowledge-graphs', 'semantic'])
    if any(word in name_lower for word in ['dopamine', 'neuroscience', 'brain', 'psychology']):
        additional_tags.extend(['neuroscience', 'psychology'])
    if any(word in name_lower for word in ['habit', 'atomic']):
        additional_tags.append('productivity')
    
    # Combine and deduplicate
    all_tags = base_tags + additional_tags
    unique_tags = []
    seen = set()
    for tag in all_tags:
        if tag not in seen and len(unique_tags) < 4:
            unique_tags.append(tag)
            seen.add(tag)
    
    return ', '.join(unique_tags[:4])

def collect_files():
    """Collect all files from the source directories"""
    files_data = []
    
    # Process markdown files
    markdown_dir = SOURCE_DIR / 'markdown'
    for category_dir in sorted(markdown_dir.iterdir()):
        if category_dir.is_dir():
            category = category_dir.name
            for md_file in sorted(category_dir.glob('*.md')):
                # Skip Zone.Identifier files
                if '.md' in md_file.name and not ':' in md_file.name:
                    title = extract_title_from_file(md_file)
                    content_type = determine_content_type(md_file, '.md')
                    tags = get_tags_for_file(category, md_file)
                    rel_path = f"markdown/{category}/{md_file.name}"
                    
                    files_data.append({
                        'title': title,
                        'category': category,
                        'type': content_type,
                        'tags': tags,
                        'format': 'MD',
                        'path': rel_path
                    })
    
    # Process markdown_output files
    output_dir = SOURCE_DIR / 'markdown_output'
    for md_file in sorted(output_dir.glob('*.md')):
        title = extract_title_from_file(md_file)
        content_type = 'Book'  # These are book summaries
        tags = get_tags_for_file('personal-development', md_file)
        rel_path = f"markdown_output/{md_file.name}"
        
        files_data.append({
            'title': title,
            'category': 'book-summaries',
            'type': content_type,
            'tags': tags,
            'format': 'MD',
            'path': rel_path
        })
    
    # Process PDF files
    pdf_dir = SOURCE_DIR / 'pdf'
    for pdf_file in sorted(pdf_dir.glob('*.pdf')):
        title = pdf_file.stem
        content_type = 'Book'
        tags = get_tags_for_file('personal-development', pdf_file)
        rel_path = f"pdf/{pdf_file.name}"
        
        files_data.append({
            'title': title,
            'category': 'books',
            'type': content_type,
            'tags': tags,
            'format': 'PDF',
            'path': rel_path
        })
    
    # Process JSON schema files
    schemas_dir = SOURCE_DIR / 'schemas'
    for json_file in sorted(schemas_dir.glob('*.json')):
        title = json_file.stem.replace('_', ' ')
        content_type = 'Schema/Data'
        tags = get_tags_for_file('ontology', json_file)
        rel_path = f"schemas/{json_file.name}"
        
        files_data.append({
            'title': title,
            'category': 'schemas',
            'type': content_type,
            'tags': tags,
            'format': 'JSON',
            'path': rel_path
        })
    
    return files_data

def create_excel_file(files_data):
    """Create the Excel file with formatting"""
    wb = Workbook()
    ws = wb.active
    ws.title = 'Index'
    
    # Define styles
    header_fill = PatternFill(start_color='1F4E79', end_color='1F4E79', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF', name='Arial', size=11)
    header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    light_blue_fill = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid')
    regular_font = Font(name='Arial', size=10)
    regular_alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)
    
    # Add header row
    headers = ['Title', 'Category', 'Type', 'Tags', 'Format', 'File Path']
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = header_alignment
        cell.border = border
    
    # Set column widths
    ws.column_dimensions['A'].width = 45  # Title
    ws.column_dimensions['B'].width = 20  # Category
    ws.column_dimensions['C'].width = 18  # Type
    ws.column_dimensions['D'].width = 35  # Tags
    ws.column_dimensions['E'].width = 12  # Format
    ws.column_dimensions['F'].width = 60  # File Path
    
    # Sort data by category, then title
    files_data_sorted = sorted(files_data, key=lambda x: (x['category'], x['title']))
    
    # Add data rows with alternating colors
    for row_num, file_info in enumerate(files_data_sorted, 2):
        # Alternate row shading
        if row_num % 2 == 0:
            row_fill = light_blue_fill
        else:
            row_fill = PatternFill(fill_type=None)
        
        cells_data = [
            file_info['title'],
            file_info['category'],
            file_info['type'],
            file_info['tags'],
            file_info['format'],
            file_info['path']
        ]
        
        for col_num, value in enumerate(cells_data, 1):
            cell = ws.cell(row=row_num, column=col_num)
            cell.value = value
            cell.fill = row_fill
            cell.font = regular_font
            cell.alignment = regular_alignment
            cell.border = border
    
    # Freeze top row
    ws.freeze_panes = 'A2'
    
    # Add auto-filter
    ws.auto_filter.ref = f'A1:F{len(files_data_sorted) + 1}'
    
    # Create Summary sheet
    summary_ws = wb.create_sheet('Summary')
    
    # Category counts
    category_counts = {}
    for file_info in files_data:
        cat = file_info['category']
        category_counts[cat] = category_counts.get(cat, 0) + 1
    
    # Type counts
    type_counts = {}
    for file_info in files_data:
        ftype = file_info['type']
        type_counts[ftype] = type_counts.get(ftype, 0) + 1
    
    # Add summary header
    summary_ws['A1'] = 'Category'
    summary_ws['B1'] = 'Count'
    summary_ws['A1'].font = header_font
    summary_ws['B1'].font = header_font
    summary_ws['A1'].fill = header_fill
    summary_ws['B1'].fill = header_fill
    
    # Add category data
    row = 2
    for cat, count in sorted(category_counts.items()):
        summary_ws[f'A{row}'] = cat
        summary_ws[f'B{row}'] = count
        row += 1
    
    # Add type summary
    summary_ws['D1'] = 'Content Type'
    summary_ws['E1'] = 'Count'
    summary_ws['D1'].font = header_font
    summary_ws['E1'].font = header_font
    summary_ws['D1'].fill = header_fill
    summary_ws['E1'].fill = header_fill
    
    row = 2
    for ctype, count in sorted(type_counts.items()):
        summary_ws[f'D{row}'] = ctype
        summary_ws[f'E{row}'] = count
        row += 1
    
    # Add total
    total_row = len(category_counts) + 2
    summary_ws[f'A{total_row}'] = 'TOTAL'
    summary_ws[f'B{total_row}'] = sum(category_counts.values())
    summary_ws[f'A{total_row}'].font = Font(bold=True, name='Arial')
    summary_ws[f'B{total_row}'].font = Font(bold=True, name='Arial')
    
    summary_ws.column_dimensions['A'].width = 25
    summary_ws.column_dimensions['B'].width = 12
    summary_ws.column_dimensions['D'].width = 25
    summary_ws.column_dimensions['E'].width = 12
    
    # Save workbook
    wb.save(OUTPUT_FILE)
    print(f"Excel file created successfully: {OUTPUT_FILE}")
    print(f"Total files indexed: {len(files_data)}")

if __name__ == '__main__':
    print("Collecting files from knowledge library...")
    files_data = collect_files()
    print(f"Found {len(files_data)} files")
    print("Creating Excel spreadsheet...")
    create_excel_file(files_data)
    print("Done!")
