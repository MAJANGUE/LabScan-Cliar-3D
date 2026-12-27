# LABORATÓRIO Ciliado3D v2.0

Aplicação científica **experimental**, Python/Flask, preparada para GitHub e Vercel. Interface moderna azul e branca.

## Instalação local

```bash
python -m venv .venv
# ativa o ambiente virtual
pip install -r requirements.txt
python app.py
```

Abre http://127.0.0.1:5000. Endpoints: `/api/health` e `/api/taxa`.

## Publicação GitHub → Vercel

1. Descompacta o ZIP. Cria um repositório GitHub e envia os **conteúdos da pasta** `Laboratorio_Ciliado3D` para a raiz do repositório.
2. Em https://vercel.com/new escolhe **Import Git Repository** e seleciona o repositório.
3. Vercel deteta `app.py` com a instância `app` e `requirements.txt`. Não precisas de configurar Build Command ou Output Directory.
4. Publica e visita `/api/health` para verificar a API.
5. Se o painel de configuração pedir o diretório raiz, usa a pasta que contém `app.py`.

## Funcionalidades

- Deteção preliminar de objetos por limiar de intensidade e componentes conectadas (JavaScript local).
- Morfometria por momentos de segunda ordem (eixos principais). A aproximação deve ser validada com medidas manuais.
- Calibração µm/pixel da imagem original; sem calibração, resultados apenas em pixels.
- Revisão taxonómica **manual**, catálogo de 12 géneros e bibliografia com proveniência.
- Exportação de dados e metadados para CSV e JSON, sem upload das imagens para o servidor.
- Calculadora de concentração com volume efetivamente contado e diluição.
- Modelo elipsoidal 3D ilustrativo e rotativo, sem alegação de reconstrução real.

## Limitações científicas e técnicas

**Não é um classificador de IA treinado**. Não pode identificar automaticamente géneros/espécies nem diagnosticar doenças. As descrições taxonómicas são resumos de fontes, não chaves taxonómicas validadas. O processamento por limiar falha com células sobrepostas, fundo heterogéneo e artefactos. A imagem é redimensionada para até 800 px no maior lado, e as áreas exportadas são em pixels da imagem processada. Os comprimentos em µm aplicam o fator de escala da imagem original. O modelo 3D não mede profundidade real. A calculadora de concentração requer protocolo de contagem e fator de diluição corretos. O protótipo não armazena histórico no servidor; exporta os relatórios localmente.

## Evidência documental incorporada

- Changana & da Silva (2024), identificação de ciliados em caprinos de Montepuez. DOI: 10.22407/1984-5693.2024.v16.p.e20241601.
- Zapata-Salas & Polanco-Echeverry (2010), estruturas de ciliados ruminais. Hechos Microbiol. 1(2):67-69.
- Oliveira, Nogueira Filho & Lucci (1989), dinâmica dos ciliados em caprinos. Rev. Fac. Med. Vet. Zootec. Univ. S. Paulo 26(1):15-20.
- Rossi (2013), dissertação UFJF, taxonomia, morfologia e filogenia molecular de ciliados ruminais.

As fontes são citadas e resumidas; PDFs e fotomicrografias de terceiros não são redistribuídos no projeto.

## Próximos requisitos para validação

Imagens originais com escala, anotações de especialistas por célula, separação por animal na avaliação de modelos, métricas de precisão/recall, validação externa e aquisição multi-plano para reconstrução 3D verdadeira.
