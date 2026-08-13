import os
import re

def parse_whatsapp_txt(extract_dir):
    """Encontra o arquivo .txt da conversa e lê suas linhas."""
    txt_file = None
    for file in os.listdir(extract_dir):
        if file.endswith(".txt"):
            txt_file = os.path.join(extract_dir, file)
            break
            
    if not txt_file:
        return []

    lines = []
    with open(txt_file, 'r', encoding='utf-8') as f:
        # Regex básico que captura data, hora, remetente e mensagem (funciona para Android e iOS)
        pattern = re.compile(r'^\[?(.*?)(?:\]| -) (.*?): (.*)$')
        for line in f:
            match = pattern.match(line.strip())
            if match:
                date_time, sender, message = match.groups()
                lines.append({"datetime": date_time, "sender": sender, "message": message})
            else:
                # Se não casar com o regex, é continuação da mensagem anterior
                if lines:
                    lines[-1]["message"] += f"\n{line.strip()}"
                    
    return lines
