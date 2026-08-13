import os
import zipfile
import shutil

def extract_zip(zip_path, extract_to):
    """Extrai o arquivo zip de upload."""
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)

def create_result_zip(source_dir, output_zip_path):
    """Cria um arquivo zip com o Markdown e as mídias."""
    with zipfile.ZipFile(output_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(source_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, source_dir)
                zipf.write(file_path, arcname)

def cleanup_dirs(*dirs):
    """Remove diretórios temporários após o processamento."""
    for d in dirs:
        if os.path.exists(d):
            shutil.rmtree(d)
