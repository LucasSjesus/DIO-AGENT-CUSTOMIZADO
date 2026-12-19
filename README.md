# DIO Agent — Especialista em Segurança e Infraestrutura Linux

## Sobre o projeto

Este projeto consiste na evolução do DIO Agent, um agente de IA desenvolvido para auxiliar estudantes durante sua jornada de aprendizado na plataforma DIO.

Nesta evolução, o agente recebeu uma especialização em **Segurança da Informação**, com foco na análise de vulnerabilidades, investigação de CVEs e segurança de servidores Linux.

A proposta é transformar o agente em um mentor capaz não apenas de responder perguntas, mas também de orientar investigações técnicas e explicar os procedimentos utilizados.

## Especialização escolhida

Escolhi Segurança da Informação porque é uma área importante para profissionais de tecnologia, especialmente para quem trabalha com infraestrutura, administração de servidores e DevOps.

O agente foi especializado em duas áreas:

### 1. Análise de vulnerabilidades

Skill: `vulnerability-analysis`

Permite ao agente:

- Identificar e analisar vulnerabilidades.
- Investigar CVEs e compreender seus impactos.
- Avaliar riscos e prioridades de correção.
- Orientar sobre medidas de mitigação.
- Explicar ferramentas e conceitos de segurança.

Arquivo: `skills/vulnerability-analysis/SKILL.md`

### 2. Análise de CVEs em servidores Linux

Skill: `linux-cve-analysis`

Voltada especificamente para profissionais de infraestrutura e SysAdmin.

Permite ao agente:

- Identificar CVEs que podem afetar servidores Linux.
- Analisar versões de kernels e pacotes instalados.
- Verificar a aplicabilidade de vulnerabilidades.
- Considerar correções disponibilizadas por backports das distribuições.
- Orientar sobre atualizações e correções de segurança.
- Ensinar comandos e ferramentas utilizados durante a investigação.

Arquivo: `skills/linux-cve-analysis/SKILL.md`

## Arquivos criados ou alterados

| Arquivo | Alteração | Objetivo |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Orientar análises gerais de vulnerabilidades. |
| `skills/linux-cve-analysis/SKILL.md` | Criado | Especializar o agente na identificação de CVEs em servidores Linux. |
| `skills/linux-cve-analysis/README.md` | Criado | Documentar a finalidade e utilização da skill Linux. |
| `AGENTS.md` | Alterado | Adicionar as novas skills à orientação de comportamento do agente. |
| Arquivo de persona | Alterado | Incluir a especialização em segurança, mantendo a identidade de mentor educacional. |

## Como executar o agente

O projeto utiliza o harness disponibilizado pela estrutura original do DIO Agent.

Para executar:

1. Clone o repositório.
2. Acesse a pasta do projeto.
3. Instale as dependências indicadas pelo projeto.
4. Configure as variáveis de ambiente necessárias.
5. Execute o agente utilizando o comando de inicialização definido pelo harness.

> Consulte o `README.md` original do projeto para os comandos e requisitos específicos de execução.

## Melhoria escolhida

A principal melhoria foi transformar o agente em um mentor especializado em segurança e infraestrutura Linux.

Além de apresentar informações sobre vulnerabilidades, ele deve orientar o estudante durante a investigação, explicar os comandos utilizados e ajudar a compreender se uma CVE realmente afeta determinado servidor.

Isso é especialmente importante porque nem toda CVE identificada em uma versão de pacote significa que o servidor está vulnerável. É necessário considerar fatores como backports, configurações, versões corrigidas e condições de exploração.

O objetivo é fazer com que o estudante desenvolva autonomia para realizar análises de segurança em ambientes Linux.

## Evidências do projeto

Os prints abaixo podem demonstrar a evolução e o funcionamento do agente:

- **Análise do `app.py`:** demonstrar como o agente compreende a estrutura e o funcionamento do projeto.
- **Perguntas de contexto:** mostrar como o agente solicita informações sobre a distribuição Linux, versão do kernel e pacotes instalados antes de iniciar uma análise.
- **Análise de CVE:** apresentar uma investigação orientada pelo agente.
- **Comparação com um chat genérico:** utilizar a mesma pergunta nos dois ambientes e comparar a profundidade, organização e contextualização das respostas.

## Resultado esperado

Com essa evolução, o DIO Agent passa a oferecer suporte mais direcionado para estudantes interessados em Segurança da Informação, administração Linux e infraestrutura.

Mais do que fornecer respostas prontas, a proposta é ensinar o raciocínio técnico necessário para identificar, investigar e corrigir vulnerabilidades.
