# seek.py - Módulo de busca de arquivos
# ISSO RODA NA MÁQUINA DA VÍTIMA - apenas para estudo autorizado!

import os
import sys

def search_files(directory, pattern):
    """
    Busca arquivos que contenham o padrão no nome
    Exemplo: procurar por 'senha' ou '.txt'
    """
    results = []
    for root, dirs, files in os.walk(directory):
        # Pula pastas do sistema pra não travar
        if 'Windows' in root or 'System32' in root:
            continue
        for file in files:
            if pattern.lower() in file.lower():
                full_path = os.path.join(root, file)
                results.append(full_path)
    return results

def main():
    if len(sys.argv) < 2:
        print("Uso: seek.py <palavra_busca>")
        sys.exit(1)
    
    pattern = sys.argv[1]
    print(f"[+] Buscando por '{pattern}' em C:\\...")
    
    results = search_files("C:\\", pattern)
    
    print(f"\n[+] Encontrados {len(results)} arquivos:")
    for r in results:
        print(f"    - {r}")

if __name__ == "__main__":
    main()