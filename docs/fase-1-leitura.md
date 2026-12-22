# Fase 1 — leitura executiva: ouvir medindo a própria escuta

A fase 1 constrói o listening da empresa fictícia: 6.000 respondentes
sintéticos, quatro campi, quatro operações, três modos de trabalho e
cinco blocos Likert de 1 a 5 (liderança, reconhecimento,
desenvolvimento, bem-estar e pertencimento), com pipeline em camadas
(raw, staging, mart), margem de erro, ponderação por não-resposta e
supressão de células pequenas. A pergunta que organiza a leitura é
anterior ao clima: quem respondeu, quem faltou e o que a ausência faz
com a média.

## Quem respondeu — e o limite da taxa de resposta

A base reúne somente respondentes; não há população convidada nem
não-respondentes gerados. Portanto, não existe taxa de resposta
calculável nesta base — declarar um percentual seria inventar o
denominador. O que se mede é a composição de quem respondeu contra a
composição-alvo declarada da população fictícia:

| Recorte | Respondentes | Composição observada | Composição-alvo |
|---|---:|---:|---:|
| Natal | 2.126 | 35,4% | 25% |
| São Paulo | 1.798 | 30,0% | 25% |
| Curitiba | 1.234 | 20,6% | 25% |
| Belo Horizonte | 842 | 14,0% | 25% |
| Presencial | 2.677 | 44,6% | 50% |
| Remoto | 2.097 | 35,0% | 30% |
| Híbrido | 1.226 | 20,4% | 20% |

A composição-alvo — campi com 25% cada; presencial 50%, remoto 30%,
híbrido 20% — é premissa de desenho declarada, não população
observada. Sem correção, a média geral fala mais alto por Natal e
São Paulo, e mais baixo por Belo Horizonte, justamente o campus
menor na amostra.

## Achados por campus

Percentual favorável é a parcela de notas 4 e 5. No bloco bem-estar:

| Campus | n | Bem-estar (média) | Pertencimento (média) | Favorável bem-estar | Margem de erro (95%) |
|---|---:|---:|---:|---:|---:|
| Belo Horizonte | 842 | 3,82 | 3,81 | 65,2% | 3,2 p.p. |
| São Paulo | 1.798 | 3,71 | 3,67 | 60,8% | 2,3 p.p. |
| Curitiba | 1.234 | 3,68 | 3,70 | 59,8% | 2,7 p.p. |
| Natal | 2.126 | 3,67 | 3,65 | 58,0% | 2,1 p.p. |

Os intervalos de Belo Horizonte e Natal não se sobrepõem: a
diferença de experiência declarada entre os dois campi não é ruído de
amostra. O modo de trabalho também separa a experiência: favorável de
bem-estar de 68,5% no remoto contra 54,3% no presencial — leitura que
a fase 2 reencontra pelo comportamento, na saída até 90 dias.

## Ponderação por não-resposta (raking)

O raking ajusta pesos por campus e modo de trabalho até a composição
ponderada reproduzir a composição-alvo declarada. Os pesos resultantes
variam de 0,61 a 1,97: grupos sub-representados pesam quase o dobro
para serem ouvidos na proporção declarada. O resultado ponderado muda
pouco — e é essa a notícia:

- Favorável de bem-estar ponderado: Belo Horizonte 64,6% contra
  Natal 57,5% (sem ponderação, 65,2% contra 58,0%).
- Média geral de bem-estar ponderada: 3,70, igual à não ponderada.

A conclusão sobrevive à correção de composição. Ponderar não serviu
para mudar o achado; serviu para mostrar que o achado não era artefato
de quem respondeu.

## Anonimato por desenho

Células com menos de 30 respondentes são suprimidas: abaixo disso, o
recorte não é exibido, porque número sobre poucas pessoas deixa de ser
estatística e vira identificação. Nos 48 recortes campus × operação ×
modo, a menor célula tem 36 respondentes e nenhuma foi suprimida — a
regra nasce com o instrumento, antes do primeiro resultado, mesmo sem
disparar nesta base.

## O que isso sugere

A experiência declarada aponta um campus mais frágil, Natal, e um modo
de trabalho mais frágil, o presencial. A pergunta que a fase 2 responde
é se o comportamento confirma: se as pessoas de Natal e do presencial
não só declaram experiência pior, mas também saem mais cedo.

## Limites

- Dados sintéticos com efeitos plantados no gerador: os números provam
  o método, não uma empresa real.
- Sem população convidada, não há taxa de resposta nem análise de
  não-resposta observada; a composição-alvo é premissa declarada.
- A margem de erro mede flutuação amostral do recorte; não corrige
  autosseleção de quem responde.
