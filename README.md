```markdown
# pytree

Gerador de árvore de diretórios em Python que exibe a hierarquia de pastas colorida no terminal e permite exportar a estrutura como imagem.

Funciona em Linux, macOS e Windows.

## Instalação

Instale as dependências necessárias:

```bash
pip install colored Pillow

```

## Recursos

* Saída colorida no terminal diferenciando pastas, arquivos e erros de permissão
* Conectores visuais limpos (`├──` e `└──`)
* Varredura recursiva com limite de profundidade opcional (`-d` / `--depth`)
* Exportação direta da árvore para uma imagem com tema escuro (`-o` / `--output`)
* Compatibilidade de caminhos entre sistemas operacionais

## Uso

Executar no diretório atual:

```bash
python3 tree.py

```

Especificar caminho, profundidade máxima e imagem de saída:

```bash
python3 tree.py /caminho/da/pasta -d 3 -o arvore.png

```

### Opções

* `path` — Diretório alvo (padrão: `.`)
* `-d, --depth` — Profundidade máxima de recursão
* `-o, --output` — Salvar a saída como arquivo de imagem (ex: `arvore.png`)

```

```
