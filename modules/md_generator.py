import os
import re

def generate_markdown(parsed_lines, output_path):
    """Gera o arquivo Markdown aplicando as regras de links e imagens."""
    md_content = "# Conversa do WhatsApp\n\n"
    
    # Padrões de arquivos para buscar na mensagem (ex: nome_do_arquivo.jpg)
    img_pattern = re.compile(r'([a-zA-Z0-9_\-\s]+\.(?:webp|jpg))', re.IGNORECASE)
    media_pattern = re.compile(r'([a-zA-Z0-9_\-\s]+\.(?:opus|mp4|pdf|vcf))', re.IGNORECASE)

    for line in parsed_lines:
        msg = line["message"]
        
        # 1. Tratar imagens (.webp, .jpg) -> Imagem no corpo + link
        # Formato Markdown: [![Alt](caminho)](caminho)
        def replace_img(match):
            filename = match.group(1).strip()
            return f"[![{filename}]({filename})]({filename})"
            
        msg = img_pattern.sub(replace_img, msg)
        
        # 2. Tratar outras mídias e docs (.opus, .mp4, .pdf, .vcf) -> Apenas Link
        # Formato Markdown: [Arquivo](caminho)
        def replace_media(match):
            filename = match.group(1).strip()
            return f"[{filename}]({filename})"
            
        msg = media_pattern.sub(replace_media, msg)

        # Adiciona a linha formatada ao Markdown
        md_content += f"**[{line['datetime']}] {line['sender']}:** {msg}  \n"

    # Salva o arquivo .md
    md_file_path = os.path.join(output_path, "conversa_formatada.md")
    with open(md_file_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
