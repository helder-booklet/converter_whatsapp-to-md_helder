import os
import uuid
from flask import Flask, request, render_template, send_file, flash, redirect
from werkzeug.utils import secure_filename
from modules.file_manager import extract_zip, create_result_zip, cleanup_dirs
from modules.parser import parse_whatsapp_txt
from modules.md_generator import generate_markdown

app = Flask(__name__)
app.secret_key = "super_secret_key"
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        flash('Nenhum arquivo enviado')
        return redirect('/')
        
    file = request.files['file']
    if file.filename == '':
        flash('Nenhum arquivo selecionado')
        return redirect('/')
        
    if not file.filename.endswith('.zip'):
        flash('Por favor, envie o arquivo .zip exportado do WhatsApp')
        return redirect('/')

    # Criar diretórios de trabalho únicos
    session_id = str(uuid.uuid4())
    work_dir = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
    extract_dir = os.path.join(work_dir, 'extracted')
    os.makedirs(extract_dir, exist_ok=True)

    try:
        # 1. Salvar e extrair o arquivo enviado
        zip_path = os.path.join(work_dir, secure_filename(file.filename))
        file.save(zip_path)
        extract_zip(zip_path, extract_dir)

        # 2. Fazer o parse das mensagens
        parsed_lines = parse_whatsapp_txt(extract_dir)
        if not parsed_lines:
            flash('Arquivo .txt da conversa não encontrado dentro do ZIP.')
            return redirect('/')

        # 3. Gerar o arquivo Markdown dentro da pasta extraída
        generate_markdown(parsed_lines, extract_dir)

        # 4. Compactar o resultado (Markdown + Arquivos de mídia originais)
        result_zip_path = os.path.join(work_dir, 'conversa_markdown.zip')
        create_result_zip(extract_dir, result_zip_path)

        # 5. Enviar o arquivo para o usuário (a limpeza será feita por cron/tarefa em prod, mas aqui simplificamos)
        return send_file(result_zip_path, as_attachment=True)

    except Exception as e:
        flash(f'Erro ao processar arquivo: {str(e)}')
        return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
