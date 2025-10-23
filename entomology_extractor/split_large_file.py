#!/usr/bin/env python3
"""
Script to split large text files into smaller chunks for processing
"""

import os
from pathlib import Path

def split_large_file(input_file_path, chunk_size_mb=15):
    """
    Split a large text file into smaller chunks
    
    Args:
        input_file_path: Path to the large file
        chunk_size_mb: Maximum size per chunk in MB
    """
    input_path = Path(input_file_path)
    chunk_size_bytes = chunk_size_mb * 1024 * 1024  # Convert MB to bytes
    
    print(f"📄 Splitting {input_path.name} into chunks...")
    
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split content into chunks
    chunks = []
    current_chunk = ""
    current_size = 0
    
    lines = content.split('\n')
    
    for line in lines:
        line_size = len(line.encode('utf-8'))
        
        if current_size + line_size > chunk_size_bytes and current_chunk:
            chunks.append(current_chunk)
            current_chunk = line + '\n'
            current_size = line_size
        else:
            current_chunk += line + '\n'
            current_size += line_size
    
    if current_chunk:
        chunks.append(current_chunk)
    
    # Save chunks
    output_dir = input_path.parent
    base_name = input_path.stem
    
    for i, chunk in enumerate(chunks, 1):
        chunk_file = output_dir / f"{base_name}_chunk_{i:02d}.txt"
        with open(chunk_file, 'w', encoding='utf-8') as f:
            f.write(chunk)
        print(f"✅ Created: {chunk_file.name} ({len(chunk.encode('utf-8')) / 1024 / 1024:.1f} MB)")
    
    print(f"🎉 Split into {len(chunks)} chunks")
    return len(chunks)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) != 2:
        print("Usage: python split_large_file.py <path_to_large_file>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    if not Path(file_path).exists():
        print(f"❌ File not found: {file_path}")
        sys.exit(1)
    
    split_large_file(file_path)
