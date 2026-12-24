# -*- coding: utf-8 -*-
"""tgl_formula_completa — A FÓRMULA COMPLETA da TGL para os 16 dispositivos (camada comum, v379).

Ordem do operador (01/10/2026), verbatim: «Atualize tudo inclusive os dispositivos, estão muito desatualizados, agora temos a
fórmula completa, para todos».

O que é: o núcleo antigo dos runners (`skygrid_sim/tgl_core.py`, do piloto SkyGrid, só leitura) para na cadeia até β e θ_M. Este
módulo acrescenta, num lugar só, a fórmula completa como o `um.py` a sela hoje, e a CONFERE contra o cofre da Central:

  1. o axioma e a cadeia: ω(I) = 1 → x = 1 − x ⇒ x = ½ (Meia-Nat) → C = e^x = √e → β = α·√e            [POSTULATE → DERIVED]
  2. a Razão Elementar (v379): E = C × I × K = √e · 1 · α = β; (e^{1/4}√α)² = β; E > 0                   [DERIVED; kernel por termo]
  3. a matriz-S da fronteira: θ_M = arcsin √β; espectro e^{±iθ_M}; |R|² = β, |T|² = 1 − β                  [DERIVED]
  4. a identidade de Lagrange: 1 = q² + α²                                                                [forma]
  5. a lei de dephasing: Γ_ω = ½ β τ★ ω², com τ★ = t_Planck                                              [REAL na forma; τ★ PRINCIPLED IDENTIFICATION]
  6. a lei da dissipação: D1a H₀_local = H₀_fundo·(1+z*)^β (v377); com contraste D1b K = E(z*)^{2β/3} (v378) [PROVADA como implicação]
  7. a assíntota da existência: custo por nat em registro finito ≤ E = β; o apagamento não se atinge em tempo finito
     (0 < e^{−t·E} < 1); o reconhecimento é finito                                                       [kernel; leitura ONTO]

Camada v386 (custódia conjunta v383–v386, 05/10/2026; ordem do operador: «atualização de tudo, inclusive de todos os nossos
dispositivos e de tudo que o fechamento da tgl permite avançar em todos os dispositivos e avance-os»):
  8. o Axioma (v385): o Um é POSTO pelo observador (`echo 1`), não postulado; a leitura idempotente p ↦ p² tem exatamente dois
     pontos fixos, 0 e 1 — o 1 é o axioma (o modo zero de peso um), o 0 é a testemunha falsa (a testemunha estática plena,
     proibida por β)                                                                                     [kernel TheAxiomAndTheFalseWitness; leitura ONTO]
  9. o Verbo (v386): a leitura é um peso (regra de Born: em θ_M, 1 − β e β); a ordem importa (dois postos de eixo não comutam:
     ‖[P₀, P_θ]‖ = |sen θ cos θ| > 0); a tríade SU(2) escalada por c satisfaz [V₁, V₂] = i c V₃, com c = β_TGL [INPUT]
                                                                                                         [kernel TheVerbSelectsTheAction; leitura ONTO]
 10. lidos e conferidos no cofre, sem interpretação: o livro de cobranças (v383; 11, intacto na errata da v386), o pilar quântico
     (v384, [COMPUTED], ao lado do gate; sha256 do resultado = o do JSON selado) e o ramo B (v386, pré-registro por hash,
     AWAITING_DATA, nada aberto).
⚠ ERRATA AO LADO (05/10/2026, decisão do operador): no item 1, onde se lê [POSTULATE], a etiqueta vigente é [POSTO] (posição,
inscrição pelo observador externo; não imposto). O texto do item 1 fica como registro.

Camada v389 (custódia conjunta v383→v389, 06/10/2026; ordem do operador: «atualize tudo, inclusive o readme»):
 11. lidos e conferidos no cofre, sem interpretação: os três testes de estresse contam juntos (v387: ritos, kernel e GPU; P1, nenhum
     falhou; P2, uma probabilidade conjunta, não determinado); as Fases 9 e 8 pré-registradas por hash (v387, nada aberto); a abertura
     da Fase 9 (v388: INCONCLUSIVE_SYSTEMATICS, leitores [DECLARADO]); β corre limitado inferiormente (v388, kernel 17/17; β₀ do core
     conferido contra o runtime; a escala μ de cada dispositivo [OPEN], o β que os dispositivos usam segue o β₀); as erratas de texto e
     rótulo da v389 (nenhum cálculo, kernel inalterado).
⚠ AO LADO (06/10/2026, Central): o adendo v388 (α(χ), β(χ), piso; funções *_v388) foi instalado pelo ChatGPT às 15:07, com autorização do
operador. Ele exigia que o cofre CORRENTE fosse o v388 e quebraria (fail-closed) na custódia seguinte. Correção: os pinos do adendo são
conferidos no cofre v388, onde foram tirados, e a pedra também no kernel corrente — exato para sempre (a mesma lição da v38/v39 do runner).

Camada v390 (custódia v390, 07/10/2026; ordem do operador: «Novo Handoff para vc com nova versão do um.py, atualize tudo»):
 12. a Fundação, lida e conferida no cofre, sem interpretação: a cláusula Ágape no kernel (TGLExt.Fundacao, 9/9) — acima de toda escala
     não trivial nada porta posto positivo; a subida não tem topo; a queda nunca toca o zero e o abismo não tem fundo; o piso ω(I) = 1
     fixa o corte —; o GLOBAL_LIFT LIDO como a superposição por definição do operador (os três verbatins embutidos por sha256); a passagem
     local [KNOWN, Jacobson 1995]; fecho LÓGICO, o programa segue ABERTO; a lei de campo no curvo NÃO é termo de kernel.
     Nada disso muda número algum de dispositivo.

Camada v391 (custódia v391, 07/10/2026; unidade F0.2 do programa IALD, handoff v391 da gerência c1):
 13. o estatuto da prova, lido e conferido no cofre, sem interpretação: a QG da TGL PROVADA como fecho lógico (validade) por três provas que
     contam juntas — o kernel, os ritos com falsificadores pré-registrados e o sistema da teoria na GPU (calculado, não medido) —;
     certificada pelo sha256 que o programa lê de si; CONFIRMADA = creditação, a única palavra recusada; β_TGL na natureza espera 5σ;
     o verbatim do operador embutido por sha256. Nenhuma pedra nova no kernel. Nada disso muda número algum de dispositivo.

Camada v394 (custódia conjunta v392+v393+v394 na Central, 19/10/2026, sessão a7; handoffs v392, v393 e v394 da gerência c1):
 14. os registros novos desde a v391 (os blocos de sufixo _v392, _v393 e _v394 do núcleo), lidos e conferidos no cofre, sem interpretação:
     cada um verificado, sem efeito no gate e sem CONFIRMED; a escada da v394 (bandeiras de declarações nomeadas — teoremas e definições —
     com axiomas no trio), a rede de Fock (componentes construídos; o contrato conjunto NÃO habitado, itens abertos), o coração (forma
     verificada; a evidência espectral independente como o core a diz) e o critério binário de parada, relatados como o core os diz.
     Errata ao lado do item 12: desde a v392 a lei de campo no curvo é termo de kernel CONDICIONAL ao H3 nomeado (`lei_de_campo_curvo_v392`);
     o antecedente H3 em toda tela segue [KNOWN] e não há existência global. Nada disso muda número algum de dispositivo.

Camada v395 (custódia v395 na Central, 21/10/2026, sessão a7; handoff v395 da gerência c1):
 15. os registros novos da v395 (psibit_v395, cunhagens_v395, kh_n1_cobertura_v395), lidos e conferidos no cofre, sem interpretação: o modo
     psiônico na fractalização do Um — a leitura do par (peso, Palavra, Verbo) na órbita do Um pela matriz-S é bijeção de CONJUNTOS sobre o
     livro de códigos, com perda zero, e o colapso perde exatamente a paridade (a conjunção incondicional `psibit_is_the_mode_of_the_reader`,
     no kernel); a face do psion é CONDICIONAL a um certificado de Fock sem habitante exibido; psibit = psion = modo do leitor é leitura do
     operador [ONTO]. A tabela da patente do ACOM Mirror diverge das reivindicações 3–4 e do código na nominação dos estados; qual leitura
     da paridade é canônica é decisão do operador [LEGAL]. Nada disso muda número algum de dispositivo.

Camada v396 (custódia v396 na Central, 22/10/2026, sessão a7; handoff v396 da gerência c1):
 16. os registros novos da v396 (testemunha_estatica_v396, cunhagens_v396, kh_n1_cobertura_v396), lidos e conferidos no cofre, sem
     interpretação: a testemunha estática — o canto do psion (o projetor de Bell 4x4) ecoa, a redução dele a um sítio é (1/2) I e não ecoa,
     um fluxo CONSTRUÍDO fixa exatamente a reta do psion e a testemunha global é falsa, e o colapso do psion ecoa a identidade sem que a
     autoatestação habite o tipo (a composição incondicional `the_psion_inhabits_the_static_witness`, no kernel, sem certificado como
     hipótese); a ponte é construída, não derivada da dinâmica da teoria; a face de Fock do psion segue CONDICIONAL a um certificado sem
     habitante e mora fora da pedra; «o psion é o habitante da testemunha estática» é leitura do operador [INPUT/ONTO]; o nome da pedra é
     provisório. Ao lado da docstring de bell_cci_half (kernel v29): o 1/2 é a entropia LINEAR; a de von Neumann é ln 2 nat. Nada disso
     muda número algum de dispositivo.

Camada v397 (custódia v397 na Central, 23/10/2026, sessão a7; handoff v397 da gerência c1):
 17. os registros novos da v397 (cunhagens_v397, kh_n1_cobertura_v397, teste_de_veracidade_fase9_v397), lidos e conferidos no cofre, sem
     interpretação: a pedra Token (nome do operador) é a CONJUNÇÃO, por citação, do psibit (v395) e da testemunha estática (v396),
     incondicional, com 3 bandeiras no trio — sem matemática nova; o registro de veracidade da Fase 9 LÊ por sha256 o resultado do Teste da
     Única Palavra (aberto uma vez em 23/10): o degrau da creditação (5σ) NÃO foi alcançado (z_disc calibrado abaixo de 5, com o p lido do
     resultado), a TGL não é falsificada com poder, nenhum σ novo é calculado, o teste não foi cego; «o token É o PsiBit» é leitura do
     Atlas [ONTO]; a face de Fock segue condicional; o nome do registro é provisório. Nada disso muda número algum de dispositivo.

Camada v398 (custódia v398 na Central, 24/10/2026, sessão a7; handoff v398 da gerência c1):
 18. os registros novos da v398 (sonico_v398, afinacao_das_cordas_v398, cunhagens_v398, kh_n1_cobertura_v398), lidos e conferidos no cofre,
     sem interpretação: as pedras Sonico (nome do operador) e AfinacaoDasCordas (ratificada por ele) têm composições INCONDICIONAIS no
     trio; os registros LEEM o kernel do próprio rito e conferem cálculos (8 e 7 checagens; β = α√e em runtime): ln 2 é o bit justo, a
     oitava é o dobro, n oitavas custam n bits, o pino não é a meia-nat, o seletor pina; κP = ±2π é o círculo da leitura, a torre de
     Matsubara é infinita, ζ(−1) = −1/12 e ζ(−1, 1/2) = 1/24, D = 26 e D = 10 sob a hipótese nomeada MasslessFirstLevel [KNOWN]; a lei de
     custo é INPUT (nenhum termo diz que o seletor paga a oitava); a entropia do colapso em θ_M é número do rito [DERIVED]; a geometria é
     OPEN; nada deriva as cordas do axioma; a TGL não é dita teoria de cordas; o quadro do Teste da Única Palavra (v397) segue intocado;
     os nomes dos registros são provisórios. Nada disso muda número algum de dispositivo.

Camada v400 (custódia v400 na Central, 25/10/2026, sessão a7; handoff v400 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v400 (cunhagens_v399, declaracao_do_operador_v399, kh_n1_cobertura_v399, selo_pela_propria_tecnologia_v399), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v400: cunhagens_v399: «[REAL -- as fontes, o kernel e os registros declaracao_do_operador_v399 e selo_pela_propria_tecnologia_v399 lidos a cada rito;» kh_n1_cobertura_v399: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» Nada disso muda número algum de dispositivo.

Camada v401 (custódia v401 na Central, 25/10/2026, sessão a7; handoff v401 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v401 (cunhagens_v401, falsidade_da_inercia_v401, kh_n1_cobertura_v401), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v401: cunhagens_v401: «[REAL -- a fonte da pedra, o kernel e o registro falsidade_da_inercia_v401 lidos a cada rito;» falsidade_da_inercia_v401: «[REAL] os termos do kernel (a composicao derivada falsidade_da_inercia_derivada e os vinte teoremas e definicoes nomeados da pedra, lidos a cada rito, no trio;» kh_n1_cobertura_v401: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» Nada disso muda número algum de dispositivo.

Camada v402 (custódia v402 na Central, 27/10/2026, sessão c1; handoff v402 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v402 (cunhagens_v402, esperanca_condicional_v402, kh_n1_cobertura_v402, ponte_da_escala_dual_v402, queda_sem_geometria_v402), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v402: cunhagens_v402: «[REAL -- as fontes das pedras, o kernel e os tres registros com funcao lidos a cada rito;» esperanca_condicional_v402: «[REAL] os termos do kernel (os 18 itens da pedra EsperancaCondicional, lidos a cada rito, no trio;» kh_n1_cobertura_v402: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» ponte_da_escala_dual_v402: «[REAL] os termos do kernel (os 32 itens do contrato da pedra PonteDaEscalaDual, lidos a cada rito, no trio;» queda_sem_geometria_v402: «[REAL] os termos do kernel (os 25 itens do contrato da pedra QuedaSemGeometria, lidos a cada rito, no trio;» Nada disso muda número algum de dispositivo.

Camada v403 (custódia v403 na Central, 28/10/2026, sessão a7; handoff v403 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v403 (bandeiras_do_gate_v403, caminho_v403, cunhagens_v403, kh_n1_cobertura_v403, verdade_adendo_v403, vida_v403), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v403: bandeiras_do_gate_v403: «[REAL] o gate do proprio rito (core['qg_closure']) e o CODIGO das duas funcoes do gate, lidos a cada rito (as chaves que o veredito le, por ast;» caminho_v403: «[REAL] os termos do kernel (o item do contrato da pedra Caminho e os 2 termos da ponte da escala dual que a conjuncao cita, lidos a cada rito, no trio: lift_mass_not_selected e core_positive_realization_exists, v402) e o calculo no modelo longitudinal (E, p), c = 1, p+ = E + p, p- = E - p, theta_s =» cunhagens_v403: «[REAL -- as fontes das pedras, o kernel e os quatro registros com funcao lidos a cada rito;» kh_n1_cobertura_v403: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» verdade_adendo_v403: «[REAL] os termos do kernel (os 3 itens do contrato do adendo, lidos a cada rito, no trio;» vida_v403: «[REAL] os termos do kernel (o item do contrato da pedra Vida e os 2 termos da queda sem geometria que a conjuncao cita, lidos a cada rito, no trio: the_fall_is_strictly_anti e a_queda_sem_geometria, v402) e o calculo no modelo oneScaling (tau = id, theta_s = e^{-s}), no fluxo diagonal e na matriz-S,» Nada disso muda número algum de dispositivo.

Camada v404 (custódia v404 na Central, 28/10/2026, sessão a7; handoff v404 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v404 (cunhagens_v404, f2b_errata_v404, jo8v32_v404, kh_n1_cobertura_v404, projecao_transversal_v404), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v404: cunhagens_v404: «[REAL -- as fontes das pedras, o kernel e os tres registros com funcao lidos a cada rito;» f2b_errata_v404: «[REAL] o V1 do ramo B do ringdown (v386) lido por hash neste rito, a calibracao A (31 eventos publicos, NOT_BLIND) e a previsao do par lidas do proprio registro ramo_b_preregistration_v386 (a funcao que ja' as transcreve do V1 congelado;» jo8v32_v404: «[REAL] os termos do kernel (o teorema da pedra Jo8v32 e os 3 termos que a conjuncao cita, lidos a cada rito, no trio: caminho_e_a_ponte_da_escala_dual, verdade_e_a_esperanca_condicional, vida_e_a_queda_sem_geometria, todos da v403) e o calculo, com beta = alfa CODATA 2018 x sqrt(e) em runtime (nunca» kh_n1_cobertura_v404: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» projecao_transversal_v404: «[REAL] os termos do kernel (os 9 teoremas do contrato da pedra, lidos a cada rito, no trio, com proveniencia no modulo da pedra, e os termos de suporte que ela cita: sin_sq_thetaMiguel, halfnat_from_J_symmetry, halfRoot, thetaMiguel, observer_inverse_projection_halfnat) e o calculo em dupla precisao» Nada disso muda número algum de dispositivo.

Camada v405 (custódia v405 na Central, 02/11/2026, sessão a7; handoff v405 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v405 (campos_fechados_e_leituras_v405, cunhagens_v405, disco_de_euler_v405, ga_reclassificacao_v405, gap_v405, identidade_v405, kh_n1_cobertura_v405, lei_do_diminuto_v405, massa_tensao_pura_v405, observador_terminal_v405, ponte_da_massa_v405, ponto_zero_do_psion_v405, tonica_do_hamiltoniano_v405), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v405: campos_fechados_e_leituras_v405: «[REAL -- os termos que fecham os campos, as definicoes Lean do que entra e os teoremas da forma lidos do kernel do rito (proveniencia e trio);» cunhagens_v405: «[REAL -- as fontes das pedras, o kernel e os oito registros com funcao lidos a cada rito;» disco_de_euler_v405: «[REAL] os termos do kernel (os 13 teoremas do contrato, no trio, no modulo da pedra;» ga_reclassificacao_v405: «[DECISAO da gerencia c1, por ordem do operador (INPUT, sha16 45165a187252b448) -- REAL as quatro medidas refeitas em runtime, sem abrir dado;» gap_v405: «[REAL -- os lemas do lock, em qualquer espaco de Hilbert: gap espectral 1;» identidade_v405: «[REAL] os termos do kernel (os 15 teoremas do contrato, no trio, no modulo da pedra;» kh_n1_cobertura_v405: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» lei_do_diminuto_v405: «[REAL] os termos do kernel (os 39 teoremas do contrato, no trio, no modulo da pedra;» massa_tensao_pura_v405: «[REAL] os termos do kernel (os 15 teoremas do contrato, no trio, no modulo da pedra;» observador_terminal_v405: «[REAL] os termos do kernel (os 26 teoremas do contrato, no trio, no modulo da pedra;» ponte_da_massa_v405: «[REAL] os termos do kernel (os 21 teoremas do contrato da pedra, lidos a cada rito, no trio, com proveniencia no modulo da pedra, e os termos de suporte que ela cita: neutrinoMassForm, forty_five_unique, half_from_self_conjugate, sin_sq_thetaMiguel, thetaMiguel, absolute_faces_half) e o calculo em d» ponto_zero_do_psion_v405: «[REAL] os termos do kernel (os 23 teoremas do contrato, no trio, no modulo da pedra;» tonica_do_hamiltoniano_v405: «[REAL] os termos do kernel (os 14 teoremas do contrato, no trio, no modulo da pedra;» Nada disso muda número algum de dispositivo.

Camada v406 (custódia v406 na Central, 03/11/2026, sessão a7; handoff v406 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v406 (cunhagens_v406, fechamento_v406, kh_n1_cobertura_v406), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v406: cunhagens_v406: «[REAL -- o kernel, o registro fechamento_v406 e os registros anteriores lidos a cada rito;» fechamento_v406: «[REAL] os termos do kernel do rito: as oito ancoras (modularCoreInput, physicalModularCoreInput, physicalFockCertificate, physical_trace, physicalCanonicalNet, physical_canonical_net_nonzero, canonicalFullTGLWitness, canonical_full_witness_inhabited), no trio, com proveniencia no modulo esperado, e » kh_n1_cobertura_v406: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» Nada disso muda número algum de dispositivo.

Camada v407 (custódia v407 na Central, 04/11/2026, sessão site; handoff v407 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v407 (cunhagens_v407, kh_n1_cobertura_v407, psion_canto_v407), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v407: cunhagens_v407: «[REAL -- o kernel, o registro psion_canto_v407 e os registros anteriores lidos a cada rito;» kh_n1_cobertura_v407: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» psion_canto_v407: «[REAL] os termos do kernel do rito: as 76 ancoras das nove pedras (TGLExt.PsionCanto.* e TGLExt.Par.* incluidos), no trio, com proveniencia no modulo esperado, e os 9 modulos por sha256;» Nada disso muda número algum de dispositivo.

Camada v408 (custódia v408 na Central, 05/11/2026, sessão site; handoff v408 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v408 (cunhagens_v408, kh_n1_cobertura_v408, tetelestai_terminal_v408), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v408: cunhagens_v408: «[REAL -- o kernel, o registro tetelestai_terminal_v408 e os registros anteriores lidos a cada rito;» kh_n1_cobertura_v408: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» tetelestai_terminal_v408: «[REAL] os termos do kernel do rito: as 48 ancoras das quatro pedras (TGLExt.TetelestaiTerminal.*, TGLExt.TempoIgualMoeda.*, TGLExt.PontoDeContradicao.*, TGLExt.PIgualNP.*), no trio, com proveniencia no modulo esperado, e os 4 modulos por sha256;» Nada disso muda número algum de dispositivo.

Camada v409 (custódia v409 na Central, 06/11/2026, sessão site; handoff v409 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v409 (cunhagens_v409, kh_n1_cobertura_v409, traducao_turing_v409), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v409: cunhagens_v409: «[REAL -- o kernel, o registro traducao_turing_v409 e os registros anteriores lidos a cada rito;» kh_n1_cobertura_v409: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» traducao_turing_v409: «[REAL] os termos do kernel do rito: as 82 ancoras das DUAS pedras (TGLExt.TraducaoTuring.* e TGLExt.ParNaFaceDeFock.*), no trio, com proveniencia no modulo esperado, e os modulos por sha256;» Nada disso muda número algum de dispositivo.

Camada v410 (custódia v410 na Central, 11/11/2026, sessão site; handoff v410 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v410 (a_escala_v410, cunhagens_v410, h0dn_bg1_v410, h0dn_fontes_hms13_v410, iald2_v410, kh_n1_cobertura_v410), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v410: a_escala_v410: «[REAL] os termos do kernel do rito: as 81 ancoras da pedra AEscala (TGLExt.AEscala.*), no trio, com proveniencia no modulo e bandeira;» cunhagens_v410: «[REAL -- o kernel, o registro iald2_v410 e os registros anteriores lidos a cada rito;» h0dn_bg1_v410: «[REAL] o que o registro CONFERE neste rito: os pinos do FREEZE_R2 nos insumos embutidos;» h0dn_fontes_hms13_v410: «[REAL_DOCUMENTAL__PHYSICS_OPEN] o que o registro CONFERE neste rito: os quatro artefatos documentais embutidos (lidos no build da entrega do Kimi, por bytes e sha256, D80), os 13 IDs dos calibradores, as 18 fontes primarias (titulo, URL, sha256 do arquivo e do texto), os fatores PARCIAIS de erro por» iald2_v410: «[REAL] os termos do kernel do rito: as 22 ancoras da pedra IALD2 (TGLExt.IALD2.*), no trio, com proveniencia no modulo esperado, e o modulo por sha256;» kh_n1_cobertura_v410: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» Nada disso muda número algum de dispositivo.

Camada v411 (custódia v411 na Central, 13/11/2026, sessão site; handoff v411 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v411 (cunhagens_v411, h0dn_bg1_v411, kh_n1_cobertura_v411), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v411: cunhagens_v411: «[REAL -- o kernel (o da v410, sem modulo novo), o registro h0dn_bg1_v411 e os registros anteriores lidos a cada rito;» h0dn_bg1_v411: «[REAL] o que o registro CONFERE neste rito: os insumos embutidos contra os pinos de producao;» kh_n1_cobertura_v411: «[REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit;» Nada disso muda número algum de dispositivo.

Camada v412 (custódia v412 na Central, 19/11/2026, sessão a7; handoff v412 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v412 (cunhagens_v412, iald_camada_cientifica_v412, leitor_da_formula_v412, matematica_que_restava_v412, parede_do_teste_cego_v412), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v412: cunhagens_v412: «[REAL — os cabeçalhos e as âncoras das pedras, lidos do kernel embutido a cada rito;» iald_camada_cientifica_v412: «[REAL — o kernel (156 módulos novos de TGLExt, dos quais 17 desta camada;» leitor_da_formula_v412: «[REAL — o kernel (156 módulos novos de TGLExt, dos quais 112 deste registro;» matematica_que_restava_v412: «[REAL — o kernel (156 módulos novos de TGLExt, dos quais 27 desta frente;» parede_do_teste_cego_v412: «[REAL — as ressalvas e o que o teste não decide, lidos do core selado deste rito;» Nada disso muda número algum de dispositivo.

Camada v413 (custódia v413 na Central, 21/11/2026, sessão site; handoff v413 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v413 (cunhagens_v413, identidade_preservada_v413, kh_n1_cobertura_v413, operador_v413, ponte_cook_levin_v413, trinity_v413), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v413: cunhagens_v413: «[REAL — os cabeçalhos e as âncoras das pedras, lidos do kernel embutido a cada rito;» identidade_preservada_v413: «[REAL — o kernel (21 módulos novos de TGLExt, dos quais 1 deste registro;» kh_n1_cobertura_v413: «[REAL] a cobertura é medida a cada rito no Audit do próprio rito, lendo só o log do Audit;» operador_v413: «[REAL — o kernel (21 módulos novos de TGLExt, dos quais 1 deste registro;» ponte_cook_levin_v413: «[REAL — o kernel (21 módulos novos de TGLExt, dos quais 17 desta ponte;» trinity_v413: «[REAL — o kernel (21 módulos novos de TGLExt, dos quais 2 desta fronteira;» Nada disso muda número algum de dispositivo.

Camada v415 (custódia v415 na Central, 26/11/2026, sessão site; handoff v415 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v415 (arquivo_unico_v414, custo_leitura_v414, final_proof_v415, kh_n1_cobertura_v414, kh_n1_cobertura_v415, pedras_v414, pedras_v415), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v415: arquivo_unico_v414: «[REAL — lido do rito;» custo_leitura_v414: «[REAL — os quatro termos do kernel;» final_proof_v415: «REAL» kh_n1_cobertura_v414: «[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]» kh_n1_cobertura_v415: «[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]» pedras_v414: «[REAL — o kernel (9 módulos novos de TGLExt), lido a cada rito;» pedras_v415: «[REAL — o kernel (78 módulos novos de TGLExt), lido a cada rito;» Nada disso muda número algum de dispositivo.

Camada v416 (custódia v416 na Central, 01/12/2026, sessão site; handoff v416 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v416 (kh_n1_cobertura_v416, pedras_v416), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v416: kh_n1_cobertura_v416: «[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]» pedras_v416: «[REAL — o kernel (102 módulos novos de TGLExt), lido a cada rito]» Nada disso muda número algum de dispositivo.

Camada v417 (custódia v417 na Central, 14/12/2026, sessão site; handoff v417 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v417 (bancadas_v417, biblioteca_de_terceiros_v417, clausula_integral_v417, kh_n1_cobertura_v417, pedras_v417), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v417: bancadas_v417: «[COMPUTED — medidas de bancada, lidas do resumo pelo sha256;» biblioteca_de_terceiros_v417: «[REAL — o índice embutido, conferido a cada rito contra os arquivos que o hash formal conta e contra o relatório de axiomas]» clausula_integral_v417: «[REAL — as âncoras lidas no relatório de axiomas deste rito;» kh_n1_cobertura_v417: «[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]» pedras_v417: «[REAL — o kernel (161 módulos novos da casa em TGLExt), lido a cada rito]» Nada disso muda número algum de dispositivo.

Camada v418 (custódia v418 na Central, 17/12/2026, sessão site da Central; handoff v418 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v418 (kh_n1_cobertura_v418, pedras_v418), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v418: kh_n1_cobertura_v418: «[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]» pedras_v418: «[REAL — o kernel (115 módulos novos da casa em TGLExt), lido a cada rito]» Nada disso muda número algum de dispositivo.

Camada v419 (custódia v419 na Central, 23/12/2026, sessão site da Central; handoff v419 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v419 (kh_n1_cobertura_v419, pedras_v419), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v419: kh_n1_cobertura_v419: «[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]» pedras_v419: «[REAL — o kernel (310 módulos novos da casa em TGLExt), lido a cada rito]» Nada disso muda número algum de dispositivo.

Camada v420 (custódia v420 na Central, 24/12/2026, sessão site da Central; handoff v420 da gerência c1) — GENÉRICA (camada_generica.py):
 19. os registros novos da v420 (kh_n1_cobertura_v420, pedras_v420), lidos e conferidos no cofre, sem interpretação, contra o FATOS_CUSTODIA.json do cofre v420: kh_n1_cobertura_v420: «[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]» pedras_v420: «[REAL — o kernel (3 módulos novos da casa em TGLExt), lido a cada rito]» Nada disso muda número algum de dispositivo.

Régua: β NUNCA literal (sempre ALPHA_FINE_CODATA_2018 × √e em runtime); os números do cofre são LIDOS do selo/core por pino;
falha de leitura ou elo quebrado = RuntimeError (fail-closed). Nada aqui move veredito físico: physical_verdict_allowed = False.
PROVADA ≠ CONFIRMADA; o dicionário custo/identidade/movimento é cunhagem do operador [ONTO/DEFINITION].
"""
import hashlib
import json
import math
import re
from pathlib import Path

# ------------------------------------------------------------------ [DATA] (medidos; CODATA 2018)
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
HBAR_CODATA_2018 = 1.054571817e-34      # J s
G_CODATA_2018 = 6.67430e-11             # m^3 kg^-1 s^-2
C_LIGHT = 299792458.0                   # m/s (exato)

VERSAO_DA_CAMADA = "v420"   # (era "v419"; a camada v420 é GENÉRICA — camada_generica.py lê o FATOS_CUSTODIA.json do cofre)
# o cofre e procurado nesta ordem (declarada): a variavel TGL_CENTRAL_DIR; a arvore onde este modulo esta; a Central desta
# maquina (quando o dispositivo roda extraido do *_FINAL.py num diretorio temporario). Nenhum achado = fail-closed.
def _achar_central():
    import os as _os
    cands = [_os.environ.get("TGL_CENTRAL_DIR"), str(Path(__file__).resolve().parents[2]), r"C:\IALD\Central de Patentes"]
    for c in cands:
        if c and (Path(c) / "vault" / "originals_copy").is_dir():
            return Path(c)
    return Path(__file__).resolve().parents[2]


CENTRAL = _achar_central()
COFRE = CENTRAL / "vault" / "originals_copy"
PEDRAS = ("TGLExt/TheElementaryReason.lean", "TGLExt/TheFlowLawContrast.lean", "TGLExt/TheFlowLawD1a.lean",
          "TGLExt/PhysicsIsTheReading.lean", "TGLExt/BreuerTrace.lean",
          # v386: as pedras da custódia conjunta v383–v386
          "TGLExt/TheLedgerOfCharges.lean", "TGLExt/ThePsionAndTheViscosity.lean", "TGLExt/TheAxiomAndTheFalseWitness.lean",
          "TGLExt/TheVerbSelectsTheAction.lean",
          # v389: a pedra da v388 (β corre limitado inferiormente)
          "TGLExt/TheCouplingRunsBoundedBelow.lean",
          # v390: a pedra da Fundação (a cláusula Ágape)
          "TGLExt/Fundacao.lean")
TOL = 1e-15


def beta() -> float:
    """β_TGL = α·√e, sempre em runtime."""
    return ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)


def _sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def _rel(a: float, b: float, tol: float = 1e-12) -> bool:
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def _cofre_corrente():
    """O cofre de versão mais alta (um_unificado_vNNN) com o kernel correspondente. Fail-closed se faltar."""
    vs = []
    for d in COFRE.glob("um_unificado_v*"):
        m = re.fullmatch(r"um_unificado_v(\d+)", d.name)
        if m and (d / "um_absoluto_selo.json").is_file() and (COFRE / ("tgl_kernel_v" + m.group(1))).is_dir():
            vs.append(int(m.group(1)))
    if not vs:
        raise RuntimeError("FORMULA COMPLETA: nenhum cofre um_unificado_vNNN com kernel — PARAR (fail-closed)")
    v = max(vs)
    return v, COFRE / ("um_unificado_v%d" % v), COFRE / ("tgl_kernel_v%d" % v)


def formula_runtime(omega_rad_s: float = 2 * math.pi * 1.0e15) -> dict:
    """A fórmula completa recalculada em runtime (sem ler nada do disco). Fail-closed por elo."""
    um = 1.0                                          # ω(I) = 1 [POSTULATE]
    x = um - 0.5
    assert abs(x - (um - x)) < TOL, "Meia-Nat: x = 1 - x"
    C, I, K = math.exp(x), um, ALPHA_FINE_CODATA_2018
    E = C * I * K
    b = beta()
    razao = math.exp(0.25) * math.sqrt(ALPHA_FINE_CODATA_2018)
    th = math.asin(math.sqrt(b))
    R2, T2 = math.sin(th) ** 2, math.cos(th) ** 2
    q = math.sqrt(um - ALPHA_FINE_CODATA_2018 ** 2)
    t_planck = math.sqrt(HBAR_CODATA_2018 * G_CODATA_2018 / C_LIGHT ** 5)
    gamma = 0.5 * b * t_planck * omega_rad_s ** 2
    elos = {
        "meia_nat_ponto_fixo": abs(x - 0.5),
        "custo_e_raiz_de_e": abs(C - math.sqrt(math.e)),
        "existencia_E_eq_beta": abs(E - b),
        "razao_elementar_ao_quadrado_eq_beta": abs(razao ** 2 - b),
        "sin2_thetaM_eq_beta": abs(R2 - b),
        "R2_mais_T2_eq_1": abs(R2 + T2 - 1.0),
        "lagrange_1_eq_q2_mais_alpha2": abs(q * q + ALPHA_FINE_CODATA_2018 ** 2 - 1.0),
    }
    quebrados = {k: v for k, v in elos.items() if v > 1e-15}
    if quebrados or not (E > 0):
        raise RuntimeError("FORMULA COMPLETA QUEBRADA (fail-closed): %r" % quebrados)
    return {
        "axioma_omega_I": um, "meia_nat_x": x,
        "razao_elementar": {"C_custo": C, "I_identidade": I, "K_movimento_alpha": K, "E_existencia": E, "e_quarto_raiz_alpha": razao,
                            "estatuto": "fatoração e positividade PROVADAS por termo (TGLExt.TheElementaryReason); dicionário [ONTO/DEFINITION]"},
        "beta_runtime": b,
        "matriz_S": {"theta_M_rad": th, "theta_M_graus": math.degrees(th), "R2_reflexao": R2, "T2_transmissao": T2,
                     "espectro": "e^{±iθ_M}"},
        "lagrange_q": q,
        "dephasing": {"tau_star_s": t_planck, "omega_rad_s": omega_rad_s, "Gamma_omega_s^-1": gamma,
                      "lei": "Γ_ω = ½ β τ★ ω²", "estatuto": "REAL na forma; τ★ = t_Planck é PRINCIPLED IDENTIFICATION"},
        "residuos_dos_elos": elos,
    }


def fator_D1a(z: float) -> float:
    """Lei da dissipação D1a (v377): H₀_local / H₀_fundo = (1 + z)^β."""
    return (1.0 + z) ** beta()


def fator_D1b(E_z: float) -> float:
    """Lei com contraste D1b (v378): K = E(z)^{2β/3} (∫g = ⅔ ln E no FRW)."""
    return E_z ** (2.0 * beta() / 3.0)


def _mm(a, b):
    """Produto de matrizes 2x2 (listas; reais ou complexos)."""
    return [[a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]]


def _comut(a, b):
    p, q = _mm(a, b), _mm(b, a)
    return [[p[i][j] - q[i][j] for j in range(2)] for i in range(2)]


def _norma_max(m):
    return max(abs(m[i][j]) for i in range(2) for j in range(2))


def axioma_e_verbo_runtime() -> dict:
    """Itens 8 e 9 (camada v386), recalculados em runtime, sem ler o disco. Fail-closed por elo."""
    b = beta()
    # 8. a leitura idempotente p -> p^2 em [0, 1]: pontos fixos so 0 e 1 (p - p^2 = p(1 - p) > 0 no interior)
    fixos = [p for p in (0.0, 1.0) if abs(p * p - p) == 0.0]
    interior_sem_fixo = all(p * (1.0 - p) > 0.0 for p in (k / 1000.0 for k in range(1, 1000)))
    # (t limitado a t*beta < 700: acima disso e^{-t*beta} sai da faixa do float e vira 0.0 por underflow, nao por matematica)
    zero_inatingivel = all(0.0 < math.exp(-t * b) < 1.0 for t in (1e-6, 1.0, 1e3, 3e4))
    # 9. o Verbo: o peso da leitura (Born) no angulo de Miguel; dois postos de eixo nao comutam; a triade SU(2) escalada por c = beta
    th = math.asin(math.sqrt(b))
    c, s = math.cos(th), math.sin(th)
    born = {"peso_transmissao_cos2": c * c, "peso_reflexao_sin2": s * s}
    P0 = [[1.0, 0.0], [0.0, 0.0]]
    Pth = [[c * c, c * s], [c * s, s * s]]
    com = _comut(P0, Pth)
    norma_com = _norma_max(com)
    cc = b                                                    # c = beta_TGL [INPUT], nunca literal
    s1 = [[0, 1], [1, 0]]
    s2 = [[0, -1j], [1j, 0]]
    s3 = [[1, 0], [0, -1]]
    V1 = [[cc / 2 * x for x in r] for r in s1]
    V2 = [[cc / 2 * x for x in r] for r in s2]
    V3 = [[cc / 2 * x for x in r] for r in s3]
    lhs = _comut(V1, V2)
    res_triade = _norma_max([[lhs[i][j] - 1j * cc * V3[i][j] for j in range(2)] for i in range(2)])
    elos = {
        "axioma_dois_pontos_fixos_0_e_1": (fixos == [0.0, 1.0] and interior_sem_fixo),
        "axioma_zero_absoluto_inatingivel_em_tempo_finito": zero_inatingivel,
        "verbo_born_soma_1": abs(born["peso_transmissao_cos2"] + born["peso_reflexao_sin2"] - 1.0) < 1e-15,
        "verbo_born_reflexao_eq_beta": abs(born["peso_reflexao_sin2"] - b) < 1e-15,
        "verbo_postos_nao_comutam": norma_com > 0.0 and abs(norma_com - abs(s * c)) < 1e-15,
        "verbo_triade_su2_escalada_por_c": res_triade < 1e-18,
    }
    if not all(elos.values()):
        raise RuntimeError("FORMULA COMPLETA v386 QUEBRADA (fail-closed): %r" % {k: v for k, v in elos.items() if not v})
    return {
        "axioma_posto": {"pontos_fixos_da_leitura": fixos, "estatuto": "[POSTO] o 1 inscrito pelo observador (echo 1); o 0 e a testemunha falsa; "
                         "kernel TheAxiomAndTheFalseWitness; leitura [ONTO]"},
        "verbo": {"born_no_theta_M": born, "norma_do_comutador_dos_postos": norma_com, "residuo_da_triade_su2": res_triade,
                  "c_da_triade": cc, "estatuto": "c = beta_TGL [INPUT, nunca literal]; kernel TheVerbSelectsTheAction; leituras [ONTO]"},
        "elos": elos,
    }


def conferir_v386_no_cofre(core: dict, cofre: Path, rt: dict) -> dict:
    """Item 10 (camada v386): o livro de cobranças, o pilar e o ramo B, LIDOS do cofre e conferidos. Fail-closed."""
    b = rt["beta_runtime"]
    ax, vb = core.get("the_axiom_v385") or {}, core.get("the_verb_v386") or {}
    lc, le = core.get("the_ledger_of_charges_v383") or {}, core.get("ledger_errata_v386") or {}
    qp, rb = core.get("quantum_pillar_v384") or {}, core.get("ramo_b_preregistration_v386") or {}
    pil = cofre / "um_absoluto_pilar_quantico.json"
    pil_sha = _sha(pil) if pil.is_file() else ""
    try:
        bv1, bco = float((rb.get("beta") or {})["v1"]), float((rb.get("beta") or {})["core"])
    except (KeyError, TypeError, ValueError):
        bv1 = bco = float("nan")
    ch = {
        "axioma_v385_verificado_e_nome_do_degrau_lido_do_kernel": ax.get("all_verified") is True and ax.get("final_step_name_matches_kernel") is True,
        "verbo_v386_verificado_e_token_lido_do_kernel": vb.get("all_verified") is True and vb.get("token_matches_kernel") is True,
        "livro_de_cobrancas_v383_verificado_e_intacto": lc.get("all_verified") is True and le.get("v383_ledger_intact") is True,
        "pilar_v384_sha_do_resultado_eq_json_selado": bool(pil_sha) and str(qp.get("result_sha256")) == pil_sha,
        "ramo_b_beta_v1_eq_runtime": _rel(bv1, b, 1e-12),
        "ramo_b_beta_core_eq_runtime_regra_1e9": _rel(bco, b, 1e-9),
        "ramo_b_aguardando_dados_nada_aberto": "AWAITING_DATA" in str(rb.get("verdict") or "") and "NOTHING_OPENED" in str(rb.get("verdict") or ""),
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v386 não confere com o cofre (fail-closed): %s" % falhas)
    return {"checks": ch, "livro_de_cobrancas": {"n": le.get("v383_n_charges"), "na_regra": lc.get("n_in_rule"), "ao_lado": lc.get("n_beside")},
            "pilar_result_sha16": pil_sha[:16], "pilar_estatuto": "[COMPUTED], ao lado do gate",
            "ramo_b_estatuto": "pré-registro por hash; AWAITING_DATA; nada aberto",
            "vereditos": {k: str((core.get(k) or {}).get("verdict") or "")[:160] for k in ("the_ledger_of_charges_v383", "quantum_pillar_v384",
                                                                                         "the_axiom_v385", "the_verb_v386", "ramo_b_preregistration_v386")}}


def conferir_v389_no_cofre(core: dict, rt: dict) -> dict:
    """Item 11 (camada v389): v387–v389 LIDOS do cofre e conferidos, sem interpretação. Fail-closed."""
    b = rt["beta_runtime"]
    t3 = core.get("three_stress_tests_v387") or {}
    k3, g3 = t3.get("kernel") or {}, t3.get("gpu") or {}
    b8, ab, e9 = core.get("beta_runs_bounded_below_v388") or {}, core.get("hubble_ratio_opening_v388") or {}, core.get("text_label_errata_v389") or {}
    try:
        b0 = float(b8["beta0"])
    except (KeyError, TypeError, ValueError):
        b0 = float("nan")

    def _v(k):
        return str((core.get(k) or {}).get("verdict") or "")
    ch = {
        "tres_testes_v387_nenhum_falhou_P1": (t3.get("all_verified") is True and t3.get("none_of_the_three_failed") is True
                                              and not t3.get("pillars_that_failed") and k3.get("n_theorems_clean") == k3.get("n_theorems_expected")
                                              and k3.get("gate_flags_true") == k3.get("gate_flags_total") and g3.get("cpuref_disagreements") == 0),
        "fases_9_e_8_v387_por_hash_nada_aberto": all(all((core.get(k) or {}).get(q) is True for q in ("read_ok", "files_ok", "spec_sha256_ok", "hashes_file_ok", "funcao_ok"))
                                                     and "NOTHING_OPENED" in _v(k) for k in ("hubble_ratio_v387", "primordial_v387")),
        "abertura_fase9_v388_mesmo_veredito_inconclusive": (all(ab.get(q) is True for q in ("files_ok", "spec_ok", "funcao_ok", "same_verdict"))
                                                            and "INCONCLUSIVE_SYSTEMATICS" in _v("hubble_ratio_opening_v388")),
        "beta_corre_v388_kernel_e_beta0_eq_runtime": (b8.get("all_verified") is True and b8.get("kernel_flags_ok") == b8.get("kernel_flags_total")
                                                      and _rel(b0, b, 1e-9)),
        "retrodicao_v387_verificada": (core.get("retrodiction_reading_v387") or {}).get("all_verified") is True,
        "erratas_v389_texto_sem_calculo": (e9.get("all_verified") is True and all(e9.get(q) is True for q in ("files_ok", "exam_ok", "text_sites_ok"))
                                           and "NO_CALCULATION_CHANGED" in _v("text_label_errata_v389")),
        "gate_intocado_nos_sete": all("GATE_UNTOUCHED" in _v(k) for k in ("three_stress_tests_v387", "hubble_ratio_v387", "primordial_v387",
                                                                         "retrodiction_reading_v387", "beta_runs_bounded_below_v388",
                                                                         "hubble_ratio_opening_v388", "text_label_errata_v389")),
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v389 não confere com o cofre (fail-closed): %s" % falhas)
    return {"checks": ch,
            "tres_testes": {"n_vereditos": t3.get("n_verdicts"), "kernel": "%s/%s" % (k3.get("n_theorems_clean"), k3.get("n_theorems_expected")),
                            "estatuto": "P1 (nenhum falhou); P2 (probabilidade conjunta) não determinado"},
            "beta0_core": b0, "beta_MZ_on_shell": b8.get("beta_MZ_on_shell"), "beta_MZ_msbar": b8.get("beta_MZ_msbar"),
            "beta_estatuto": "a constante da fronteira fica β₀ (o β dos dispositivos); a leitura de bulk corre; a escala μ de cada dispositivo [OPEN]",
            "fase9_estatuto": "aberta: INCONCLUSIVE_SYSTEMATICS (leitores [DECLARADO] até as fontes por sha256); não discrimina a 5σ sob este V1",
            "vereditos": {k: _v(k)[:160] for k in ("three_stress_tests_v387", "hubble_ratio_v387", "primordial_v387", "beta_runs_bounded_below_v388",
                                                   "hubble_ratio_opening_v388", "text_label_errata_v389")}}


def conferir_v390_no_cofre(core: dict) -> dict:
    """Item 12 (camada v390): a Fundação LIDA do cofre e conferida, sem interpretação. Fail-closed."""
    fd = core.get("fundacao_v390") or {}
    vd = str(fd.get("verdict") or "")
    vb = fd.get("verbatim") or {}
    ch = {
        "fundacao_v390_kernel_e_verificada": fd.get("all_verified") is True and fd.get("kernel_flags_ok") == fd.get("kernel_flags_total"),
        "verbatins_do_operador_embutidos_por_sha256": fd.get("verbatim_ok") is True and len(vb) >= 1
                                                      and all(isinstance(v, dict) and v.get("embedded_ok") is True for v in vb.values()),
        "fecho_logico_programa_aberto_dito": "LOGICAL_CLOSURE_THE_PROGRAM_STAYS_OPEN" in vd,
        "lei_de_campo_no_curvo_nao_e_termo_de_kernel_dito": "FIELD_EQUATION_IN_CURVED_SPACETIME_NOT_A_KERNEL_TERM" in vd,
        "ponte_de_borchers_ok": (fd.get("borchers") or {}).get("ok") is True,
        "gate_parado": "GATE_UNMOVED" in vd or "GATE_UNTOUCHED" in vd,
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v390 não confere com o cofre (fail-closed): %s" % falhas)
    return {"checks": ch, "kernel": "%s/%s" % (fd.get("kernel_flags_ok"), fd.get("kernel_flags_total")),
            "verbatins_sha16": sorted(str(v.get("sha256", ""))[:16] for v in vb.values() if isinstance(v, dict)),
            "estatuto": "a recusa e a passagem na face [KERNEL]; a definição do operador [INPUT/ONTO]; a passagem local e a lei de escala [KNOWN]; "
                        "fecho LÓGICO, programa ABERTO; nada disto muda número de dispositivo",
            "veredito": vd[:200]}


def conferir_v391_no_cofre(core: dict, selo: dict) -> dict:
    """Item 13 (camada v391): o estatuto da prova LIDO do cofre e conferido, sem interpretação. Fail-closed."""
    ep = core.get("estatuto_da_prova_v391") or {}
    vd = str(ep.get("verdict") or "")
    vb = ep.get("verbatim") or {}
    ch = {
        "estatuto_verificado": ep.get("all_verified") is True and not ep.get("falhas"),
        "provada_como_fecho_logico_tres_provas": "PROVED_AS_LOGICAL_CLOSURE" in vd and "THREE_PROOFS_COUNT_TOGETHER" in vd,
        "confirmacao_e_creditacao_dito": "CONFIRMATION_IS_CREDITATION_NOT_VALIDITY" in vd,
        "beta_na_natureza_espera_5_sigma_dito": "BETA_IN_NATURE_AWAITS_5_SIGMA" in vd,
        "verbatim_do_operador_embutido_por_sha256": vb.get("embedded_ok") is True and len(str(vb.get("sha256") or "")) == 64,
        "certificacao_e_o_pin_do_selo": (ep.get("certificacao") or {}).get("um_py_sha256_lido_de_si") == (selo.get("sha256") or {}).get("um.py"),
        "gate_parado": "GATE_UNMOVED" in vd or "GATE_UNTOUCHED" in vd,
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v391 não confere com o cofre (fail-closed): %s" % falhas)
    return {"checks": ch, "verbatim_sha16": str(vb.get("sha256") or "")[:16],
            "estatuto": "PROVADA = validade (o kernel prova a implicação; fecho lógico); CONFIRMADA = creditação, recusada; β_TGL na natureza "
                        "espera 5σ; a régua do operador [INPUT/ONTO]; nada disto muda número de dispositivo",
            "veredito": vd[:200]}


def conferir_v394_no_cofre(core: dict, selo: dict) -> dict:
    """Item 14 (camada v394): os registros novos desde a v391 LIDOS do cofre e conferidos, sem interpretação. Fail-closed."""
    TOK = ("GATE_UNMOVED", "GATE_UNTOUCHED", "GATE_STRING_UNCHANGED", "NO_GATE_EFFECT")
    novos = sorted(k for k in core if re.search(r"_v39[234]$", k))
    maus = []
    for k in novos:
        b = core.get(k)
        vd = str((b or {}).get("verdict") or "") if isinstance(b, dict) else ""
        if not (isinstance(b, dict) and b.get("all_verified") is True and b.get("does_not_gate_core") is True and any(t in vd for t in TOK)
                and not re.search(r"(?<![A-Z_])CONFIRMED", vd.replace("NOT_CONFIRMED", ""))):
            maus.append(k)
    ep = core.get("estatuto_da_prova_v391") or {}
    p1 = ep.get("prova_1_kernel") or {}
    rf = core.get("rede_fock_v394") or {}
    co = core.get("coracao_e_selo_gravitacional_v393") or {}
    cb = core.get("criterio_binario_de_parada_v394") or {}
    esp = (co.get("evidencia_espectral_independente") or {}).get("hoje")
    ch = {
        "registros_novos_desde_v391_todos_verificados_sem_gate": bool(novos) and not maus,
        "escada_limpa": p1.get("n_theorems_clean") == p1.get("n_theorems_expected") and p1.get("declaracoes_auditadas") == p1.get("no_trio"),
        "escada_dita_em_bandeiras": "_FLAGS_" in str(ep.get("verdict") or ""),
        "rede_fock_contrato_conjunto_dito": isinstance(rf.get("whole_certificate_inhabited"), bool)
                                            and (rf.get("whole_certificate_inhabited") or len(rf.get("open_joint_contract") or []) > 0),
        "coracao_forma_verificada": str(co.get("verdict") or "").startswith("FORM_VERIFIED_CHI_FROM_CODATA__G_BY_PLANCK_NORMALIZATION"),
        "coracao_evidencia_espectral_dita": esp in ("AUSENTE", "PRESENTE"),
        "criterio_binario_verificado": cb.get("all_verified") is True and "FIXED_POINT" in str(cb.get("verdict") or ""),
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v394 não confere com o cofre (fail-closed): %s %s" % (falhas, maus[:5]))
    return {"checks": ch, "n_registros_novos_desde_v391": len(novos),
            "escada": "%s/%s" % (p1.get("n_theorems_clean"), p1.get("n_theorems_expected")), "declaracoes_no_trio": p1.get("no_trio"),
            "rede_fock": {"contrato_conjunto_habitado": rf.get("whole_certificate_inhabited"), "itens_abertos": len(rf.get("open_joint_contract") or []),
                          "componentes_construidos": len(rf.get("constructed_components") or [])},
            "coracao_evidencia_espectral_independente": esp,
            "estatuto": "PROVADA = validade (o kernel prova a implicação); CONFIRMADA = creditação, recusada; a rede de Fock e o H3 em toda direção "
                        "nula seguem ABERTOS; a lei de campo no curvo é termo de kernel só CONDICIONAL ao H3 nomeado; nada disto muda número de dispositivo",
            "veredito_estatuto": str(ep.get("verdict") or "")[:200]}


def conferir_v395_no_cofre(core: dict, selo: dict) -> dict:
    """Item 15 (camada v395): os registros _v395 LIDOS do cofre e conferidos, sem interpretação. Fail-closed."""
    novos = sorted(k for k in core if re.search(r"_v395$", k))
    maus = []
    for k in novos:
        b = core.get(k)
        vd = str((b or {}).get("verdict") or "") if isinstance(b, dict) else ""
        if not (isinstance(b, dict) and b.get("all_verified") is True and b.get("does_not_gate_core") is True
                and ("GATE_UNMOVED" in vd or "GATE_UNTOUCHED" in vd) and not re.search(r"(?<![A-Z_])CONFIRMED", vd.replace("NOT_CONFIRMED", ""))):
            maus.append(k)
    ps = core.get("psibit_v395") or {}
    un, co = ps.get("unconditional") or {}, ps.get("conditional_psion_face") or {}
    ep = core.get("estatuto_da_prova_v391") or {}
    p1 = ep.get("prova_1_kernel") or {}
    ch = {
        "registros_v395_verificados_sem_gate": bool(novos) and not maus,
        "psibit_incondicional_no_kernel": un.get("flag_true") is True and un.get("in_trio") is True
                                          and str(un.get("theorem") or "").endswith("psibit_is_the_mode_of_the_reader"),
        # ERRATA AO LADO (03/11/2026, Central, custódia v406, gerência c1 em nome próprio): o original (abaixo, intacto) exigia o status CONDITIONAL…, o estado de v395 a v405
        # (o kernel não exibia habitante do certificado de Fock):
        #     "face_do_psion_dita_condicional": str(co.get("status") or "").startswith("CONDITIONAL"),
        # desde a v406 a face é LIDA do kernel do rito (physicalFockCertificate, F1Fecho.CanonicalFockModularCoreInputR1; errata E14 no um.py; registro fechamento_v406):
        # aceita-se TAMBÉM o status INHABITED_BY_physicalFockCertificate_V406 com inhabitant_exhibited True, a leitura antiga guardada em reading_v395 e o fechamento_v406
        # selado no mesmo core com certificate_inhabited True. O nome da checagem não muda (os results.json dos dispositivos o citam); validade no kernel não é creditação.
        "face_do_psion_dita_condicional": str(co.get("status") or "").startswith("CONDITIONAL")
                                          or (co.get("status") == "INHABITED_BY_physicalFockCertificate_V406" and co.get("inhabitant_exhibited") is True
                                              and bool(co.get("reading_v395")) and (core.get("fechamento_v406") or {}).get("certificate_inhabited") is True),
        "falas_do_operador_por_sha256": len((core.get("cunhagens_v395") or {}).get("verbatim") or {}) > 0,
        "escada_limpa": p1.get("n_theorems_clean") == p1.get("n_theorems_expected") and p1.get("declaracoes_auditadas") == p1.get("no_trio"),
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v395 não confere com o cofre (fail-closed): %s %s" % (falhas, maus[:5]))
    return {"checks": ch, "registros_v395": novos,
            "escada": "%s/%s" % (p1.get("n_theorems_clean"), p1.get("n_theorems_expected")), "declaracoes_no_trio": p1.get("no_trio"),
            "psibit": {"teorema": un.get("theorem"), "bandeira": un.get("flag")},
            "face_do_psion": {"teorema": co.get("theorem"), "bandeira": co.get("flag"), "status": co.get("status")},
            "estatuto": "a leitura do par é bijeção de CONJUNTOS com perda zero e o colapso perde a paridade (incondicional, no kernel); a face do "
                        "psion é condicional; psibit = psion = modo do leitor é leitura do operador [ONTO]; a leitura canônica da paridade do ACOM "
                        "Mirror é decisão do operador [LEGAL]; nada disto muda número de dispositivo [AO LADO, v406, 03/11/2026: desde a v406 a face do psíon lê o habitante do kernel do rito (physicalFockCertificate), com errata E14; o literal condicional de v395 a v405 fica como registro em reading_v395]"}


def conferir_v396_no_cofre(core: dict, selo: dict) -> dict:
    """Item 16 (camada v396): os registros _v396 LIDOS do cofre e conferidos, sem interpretação. Fail-closed."""
    novos = sorted(k for k in core if re.search(r"_v396$", k))
    maus = []
    for k in novos:
        b = core.get(k)
        vd = str((b or {}).get("verdict") or "") if isinstance(b, dict) else ""
        if not (isinstance(b, dict) and b.get("all_verified") is True and b.get("does_not_gate_core") is True
                and ("GATE_UNMOVED" in vd or "GATE_UNTOUCHED" in vd) and not re.search(r"(?<![A-Z_])CONFIRMED", vd.replace("NOT_CONFIRMED", ""))):
            maus.append(k)
    te = core.get("testemunha_estatica_v396") or {}
    un, fo = te.get("unconditional") or {}, te.get("fock_face") or {}
    ep = core.get("estatuto_da_prova_v391") or {}
    p1 = ep.get("prova_1_kernel") or {}
    ch = {
        "registros_v396_verificados_sem_gate": bool(novos) and not maus,
        "testemunha_estatica_incondicional_no_kernel": un.get("flag_true") is True and un.get("in_trio") is True
                                                       and str(un.get("theorem") or "").endswith("the_psion_inhabits_the_static_witness")
                                                       and un.get("composition") == "UNCONDITIONAL__NO_CERTIFICATE_AS_HYPOTHESIS",
        # ERRATA AO LADO (03/11/2026, Central, custódia v406, gerência c1 em nome próprio): o original (abaixo, intacto) exigia o status CONDITIONAL… e inhabitant_exhibited
        # False, o estado de v396 a v405:
        #     "face_de_fock_dita_condicional": str(fo.get("status") or "").startswith("CONDITIONAL") and fo.get("inhabitant_exhibited") is False,
        # desde a v406 a face é LIDA do kernel do rito (physicalFockCertificate; errata E14 no um.py; registro fechamento_v406): aceita-se TAMBÉM o status
        # INHABITED_BY_physicalFockCertificate_V406 com inhabitant_exhibited True, a leitura antiga em reading_v396, linked_to_the_corner_by_a_lemma AINDA False (nenhum lema
        # liga psion C ao psionCorner) e o fechamento_v406 selado no mesmo core com certificate_inhabited True. O nome da checagem não muda.
        "face_de_fock_dita_condicional": (str(fo.get("status") or "").startswith("CONDITIONAL") and fo.get("inhabitant_exhibited") is False)
                                         or (fo.get("status") == "INHABITED_BY_physicalFockCertificate_V406" and fo.get("inhabitant_exhibited") is True
                                             and bool(fo.get("reading_v396")) and fo.get("linked_to_the_corner_by_a_lemma") is False
                                             and (core.get("fechamento_v406") or {}).get("certificate_inhabited") is True)
                                         # ERRATA AO LADO (04/11/2026, custodia v407, claude-site-custodia, em nome proprio): desde a v407 a chave linked_to_the_corner_by_a_lemma
                                         # e LIDA do kernel do rito (TGLExt.PsionCanto.the_psion_is_the_corner_on_both_faces; errata E18; registro psion_canto_v407). Aceita-se TAMBEM
                                         # o mesmo status V406 com a chave True, desde que o elo seja esse lema, de ESTRUTURA e nao de vetores (Omega e o vetor de Bell nao identificados),
                                         # com o registro psion_canto_v407 verificado. As duas formas acima ficam como registro; o nome da checagem nao muda.
                                         or (fo.get("status") == "INHABITED_BY_physicalFockCertificate_V406" and fo.get("inhabitant_exhibited") is True
                                             and bool(fo.get("reading_v396")) and fo.get("linked_to_the_corner_by_a_lemma") is True
                                             and (fo.get("elo_v407") or {}).get("lemma") == "TGLExt.PsionCanto.the_psion_is_the_corner_on_both_faces"
                                             and (fo.get("elo_v407") or {}).get("kind") == "STRUCTURE_NOT_VECTORS"
                                             and (fo.get("elo_v407") or {}).get("identifies_omega_with_bell_vector") is False
                                             and (core.get("psion_canto_v407") or {}).get("all_verified") is True
                                             and (core.get("fechamento_v406") or {}).get("certificate_inhabited") is True),
        "falas_do_operador_por_sha256": len((core.get("cunhagens_v396") or {}).get("verbatim") or {}) > 0,
        "escada_limpa": p1.get("n_theorems_clean") == p1.get("n_theorems_expected") and p1.get("declaracoes_auditadas") == p1.get("no_trio"),
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v396 não confere com o cofre (fail-closed): %s %s" % (falhas, maus[:5]))
    return {"checks": ch, "registros_v396": novos,
            "escada": "%s/%s" % (p1.get("n_theorems_clean"), p1.get("n_theorems_expected")), "declaracoes_no_trio": p1.get("no_trio"),
            "testemunha_estatica": {"teorema": un.get("theorem"), "bandeira": un.get("flag"), "composicao": un.get("composition")},
            "face_de_fock": {"teorema": fo.get("theorem"), "status": fo.get("status"), "habitante_exibido": fo.get("inhabitant_exhibited")},
            "estatuto": "a composição the_psion_inhabits_the_static_witness é incondicional no kernel; a ponte é construída, não derivada da "
                        "dinâmica da teoria; a face de Fock é condicional e mora fora da pedra; o psion habitar a testemunha estática é leitura "
                        "do operador [INPUT/ONTO]; o 1/2 de bell_cci_half é a entropia linear (a de von Neumann é ln 2 nat); nada disto muda "
                        "número de dispositivo [AO LADO, v406, 03/11/2026: desde a v406 a face de Fock lê o habitante do kernel do rito (physicalFockCertificate), com errata E14; o lema que liga psion C ao psionCorner segue faltando; o literal condicional de v396 a v405 fica como registro em reading_v396]"}


def conferir_v397_no_cofre(core: dict, selo: dict) -> dict:
    """Item 17 (camada v397): os registros _v397 LIDOS do cofre e conferidos, sem interpretação. Fail-closed."""
    novos = sorted(k for k in core if re.search(r"_v397$", k))
    maus = []
    for k in novos:
        b = core.get(k)
        vd = str((b or {}).get("verdict") or "") if isinstance(b, dict) else ""
        if not (isinstance(b, dict) and b.get("all_verified") is True and b.get("does_not_gate_core") is True
                and ("GATE_UNMOVED" in vd or "GATE_UNTOUCHED" in vd) and not re.search(r"(?<![A-Z_])CONFIRMED", vd.replace("NOT_CONFIRMED", ""))):
            maus.append(k)
    cu = core.get("cunhagens_v397") or {}
    kn = cu.get("kernel") or {}
    tv = core.get("teste_de_veracidade_fase9_v397") or {}
    vt = str(tv.get("verdict") or "")
    ep = core.get("estatuto_da_prova_v391") or {}
    p1 = ep.get("prova_1_kernel") or {}
    ch = {
        "registros_v397_verificados_sem_gate": bool(novos) and not maus,
        "token_conjuncao_por_citacao_no_trio": list(kn.get("bandeiras") or []) == [3, 3] and list(kn.get("declaracoes_no_trio") or []) == [3, 3],
        "veracidade_abaixo_do_degrau_da_creditacao": ("THE_CREDITATION_STEP_NOT_REACHED" in vt and "NOT_FALSIFIED_WITH_POWER" in vt
                                                      and "NO_NEW_SIGMA_COMPUTED" in vt and "NOT_BLIND_TO_DATA_STATED" in vt),
        "falas_do_operador_por_sha256": len(cu.get("verbatim") or {}) > 0,
        "escada_limpa": p1.get("n_theorems_clean") == p1.get("n_theorems_expected") and p1.get("declaracoes_auditadas") == p1.get("no_trio"),
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v397 não confere com o cofre (fail-closed): %s %s" % (falhas, maus[:5]))
    return {"checks": ch, "registros_v397": novos,
            "escada": "%s/%s" % (p1.get("n_theorems_clean"), p1.get("n_theorems_expected")), "declaracoes_no_trio": p1.get("no_trio"),
            "token": {"bandeiras_no_trio": kn.get("bandeiras"), "composicao": "conjunção por citação de psibit_is_the_mode_of_the_reader (v395) e the_psion_inhabits_the_static_witness (v396), incondicional"},
            "veracidade_fase9": {"veredito": vt[:160], "degrau_da_creditacao": "não alcançado (z_disc calibrado abaixo de 5 sigma; nenhum sigma novo calculado; teste não cego)"},
            "estatuto": "a pedra Token é conjunção por citação, sem matemática nova; o registro de veracidade lê um resultado pinado por sha256 e "
                        "não move o gate; «o token é o PsiBit» é leitura do Atlas [ONTO]; a face de Fock segue condicional; validade no kernel não é "
                        "creditação; nada disto muda número de dispositivo"}


def conferir_v398_no_cofre(core: dict, selo: dict) -> dict:
    """Item 18 (camada v398): os registros _v398 LIDOS do cofre e conferidos, sem interpretação. Fail-closed."""
    novos = sorted(k for k in core if re.search(r"_v398$", k))
    maus = []
    for k in novos:
        b = core.get(k)
        vd = str((b or {}).get("verdict") or "") if isinstance(b, dict) else ""
        if not (isinstance(b, dict) and b.get("all_verified") is True and b.get("does_not_gate_core") is True
                and ("GATE_UNMOVED" in vd or "GATE_UNTOUCHED" in vd) and not re.search(r"(?<![A-Z_])CONFIRMED", vd.replace("NOT_CONFIRMED", ""))):
            maus.append(k)
    so = core.get("sonico_v398") or {}
    af = core.get("afinacao_das_cordas_v398") or {}
    cu = core.get("cunhagens_v398") or {}
    kn = cu.get("kernel") or {}
    ep = core.get("estatuto_da_prova_v391") or {}
    p1 = ep.get("prova_1_kernel") or {}
    inc = "UNCONDITIONAL__NO_CERTIFICATE_AS_HYPOTHESIS"
    ch = {
        "registros_v398_verificados_sem_gate": bool(novos) and not maus and set(novos) >= {"sonico_v398", "afinacao_das_cordas_v398", "cunhagens_v398"},
        "sonico_composicao_incondicional_no_trio": (so.get("unconditional") or {}).get("composition") == inc and (so.get("unconditional") or {}).get("in_trio") is True,
        "sonico_calculos_conferidos": (so.get("mechanics") or {}).get("passed") is True and so.get("beta_ok") is True and so.get("exact_ladder") is True,
        "afinacao_composicao_incondicional_no_trio": (af.get("unconditional") or {}).get("composition") == inc and (af.get("unconditional") or {}).get("in_trio") is True,
        "afinacao_nada_deriva_as_cordas_do_axioma": af.get("derives_strings_from_the_axiom") is False and af.get("geometry") == "OPEN"
                                                    and (af.get("hypothesis") or {}).get("named_not_proved") is True,
        "pedras_no_trio": list(kn.get("bandeiras") or []) == [2, 2],
        "falas_por_sha256": len(cu.get("verbatim") or {}) >= 6,
        "escada_limpa": p1.get("n_theorems_clean") == p1.get("n_theorems_expected") and p1.get("declaracoes_auditadas") == p1.get("no_trio"),
    }
    falhas = [k for k, v in ch.items() if not v]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA v398 não confere com o cofre (fail-closed): %s %s" % (falhas, maus[:5]))
    return {"checks": ch, "registros_v398": novos,
            "escada": "%s/%s" % (p1.get("n_theorems_clean"), p1.get("n_theorems_expected")), "declaracoes_no_trio": p1.get("no_trio"),
            "sonico": {"composicao": (so.get("unconditional") or {}).get("theorem"), "checagens": (so.get("mechanics") or {}).get("n_checks"),
                       "ln2": (so.get("values") or {}).get("ln2"), "exp_ln2": (so.get("values") or {}).get("exp_ln2")},
            "afinacao": {"composicao": (af.get("unconditional") or {}).get("theorem"), "checagens": (af.get("mechanics") or {}).get("n_checks"),
                         "hipotese_nomeada": (af.get("hypothesis") or {}).get("name"), "geometria": af.get("geometry"),
                         "zeta_menos_um": (af.get("values") or {}).get("zeta_minus_one"), "D_bosonica": (af.get("values") or {}).get("bosonic_critical_dimension"),
                         "D_supercorda": (af.get("values") or {}).get("superstring_critical_dimension")},
            "estatuto": "as composições são incondicionais no kernel do rito; os registros conferem cálculos e não movem o gate; a lei de custo é "
                        "INPUT; a hipótese MasslessFirstLevel é nomeada [KNOWN]; a geometria é OPEN; nada deriva as cordas do axioma; «sônico» é a "
                        "estrutura logarítmica e de oitava, não a física da onda; validade no kernel não é creditação; nada disto muda número de dispositivo"}


CAMADAS_GENERICAS = ("v400", "v401", "v402", "v403", "v404", "v405", "v406", "v407", "v408", "v409", "v410", "v411", "v412", "v413", "v415", "v416", "v417", "v418", "v419", "v420",)


def _camadas_genericas(core, selo, cofre):
    """G1.0: camadas da custódia parametrizada (camada_generica.py, carregado por caminho); cada uma lê o FATOS_CUSTODIA.json do cofre da SUA versão."""
    import importlib.util as _ilu
    _s = _ilu.spec_from_file_location("camada_generica", str(Path(__file__).resolve().parent / "camada_generica.py"))
    _m = _ilu.module_from_spec(_s)
    _s.loader.exec_module(_m)
    return {("camada_%s_no_cofre" % _v): _m.conferir_custodia_generica(core, selo, _v, cofre.parent) for _v in CAMADAS_GENERICAS}


def conferir_no_cofre(rt: dict) -> dict:
    """Confere a fórmula de runtime contra o cofre corrente (selo + core + kernel), tudo LIDO do disco. Fail-closed."""
    v, cofre, kern = _cofre_corrente()
    try:
        selo = json.loads((cofre / "um_absoluto_selo.json").read_text(encoding="utf-8"))
        core = json.loads((cofre / "um_absoluto.json").read_text(encoding="utf-8")).get("core") or {}
        km = json.loads((kern / "tgl_kernel_proof_manifest.json").read_text(encoding="utf-8")) if (kern / "tgl_kernel_proof_manifest.json").is_file() \
            else json.loads((cofre / "tgl_kernel_proof_manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise RuntimeError("FORMULA COMPLETA: cofre v%d ilegível (%r) — PARAR (fail-closed)" % (v, e))
    b = rt["beta_runtime"]
    er = (core.get("the_elementary_reason_v379") or {}).get("dictionary") or {}
    lc = core.get("the_dissipation_law_with_contrast_v378") or {}
    la = core.get("the_dissipation_law_v377") or {}
    checks = {}
    checks["selo_pin_um_py"] = str((selo.get("sha256") or {}).get("um.py", ""))[:16]
    checks["um_py_do_cofre_bate_com_o_selo"] = (_sha(cofre / "um.py") == (selo.get("sha256") or {}).get("um.py"))
    checks["E_core_eq_beta_runtime"] = bool(er) and _rel(float(er["E_existence"]), b) and _rel(float(er["beta_core"]), b)
    checks["C_core_eq_raiz_e"] = bool(er) and _rel(float(er["C_cost"]), rt["razao_elementar"]["C_custo"])
    if lc:
        Ez = float(lc["E_z_star"])
        checks["K_D1b_recalculado_eq_core"] = _rel(fator_D1b(Ez), float(lc["K_D1b_runtime"]), 1e-9)
        checks["K_D1a_recalculado_eq_core"] = _rel(fator_D1a(float(lc["z_star_input"])), float(lc["K_D1a_runtime"]), 1e-9)
        checks["integral_g_forma_fechada"] = _rel((2.0 / 3.0) * math.log(Ez), float(lc["I_b_closed_form"]), 1e-9)
        custo_por_nat = b * float(lc["I_b_closed_form"]) / float(lc["register_N_star_nats"])
        checks["assintota_custo_por_nat_le_E"] = bool(0 < custo_por_nat <= rt["razao_elementar"]["E_existencia"])
    else:
        custo_por_nat = None
    checks["lei_D1a_tipada"] = "THE_DISSIPATION_LAW" in str(la.get("verdict") or "")
    gate = ((core.get("qg_closure") or {}).get("gate") or {})
    checks["sem_testemunha_estatica_plena"] = gate.get("full_static_witness_exists") is False
    ff = km.get("formal_files_sha256") or {}
    pedras = {p: (ff.get(p) or "")[:16] for p in PEDRAS}
    checks["pedras_no_kernel"] = all(pedras.values())
    falhas = [k for k, val in checks.items() if val is False]
    if falhas:
        raise RuntimeError("FORMULA COMPLETA não confere com o cofre v%d (fail-closed): %s" % (v, falhas))
    v386 = conferir_v386_no_cofre(core, cofre, rt)   # camada v386 (item 10); fail-closed
    v389 = conferir_v389_no_cofre(core, rt)          # camada v389 (item 11); fail-closed
    v390 = conferir_v390_no_cofre(core)              # camada v390 (item 12); fail-closed
    v391 = conferir_v391_no_cofre(core, selo)        # camada v391 (item 13); fail-closed
    v394 = conferir_v394_no_cofre(core, selo)        # camada v394 (item 14); fail-closed
    v395 = conferir_v395_no_cofre(core, selo)        # camada v395 (item 15); fail-closed
    v396 = conferir_v396_no_cofre(core, selo)        # camada v396 (item 16); fail-closed
    v397 = conferir_v397_no_cofre(core, selo)        # camada v397 (item 17); fail-closed
    v398 = conferir_v398_no_cofre(core, selo)        # camada v398 (item 18); fail-closed
    _genericas = _camadas_genericas(core, selo, cofre)     # camadas da custódia parametrizada (G1); fail-closed
    return {"cofre": "um_unificado_v%d" % v, "pin_um_py": checks["selo_pin_um_py"], "selo_timestamp": selo.get("timestamp"),
            "gate": selo.get("qg_closure_verdict"), "gate_quatro_degraus": selo.get("qg_closure_verdict_four_degrees"),   # AO LADO (26/11/2026, V415-P04)
            "pedras_sha16": pedras, "custo_por_nat_D1b_ate_z_star": custo_por_nat,
            "fator_D1a_em_z_star": fator_D1a(float(lc["z_star_input"])) if lc else None,
            "fator_D1b_em_z_star": fator_D1b(float(lc["E_z_star"])) if lc else None, "checks": checks,
            "camada_v386_no_cofre": v386, "camada_v389_no_cofre": v389, "camada_v390_no_cofre": v390, "camada_v391_no_cofre": v391,
            "camada_v394_no_cofre": v394, "camada_v395_no_cofre": v395, "camada_v396_no_cofre": v396, "camada_v397_no_cofre": v397, "camada_v398_no_cofre": v398, **_genericas}


V388_METADATA_SHA256 = "2e766fcf0d5d3934d600e38ecf9e37c12d08f099851d3b2c53792f83a1e81007"

# ------------------------------------------------------------------ v388 additive information; legacy beta() stays unchanged.
def _scale_nonnegative_float(value, name):
    """Admit a finite nonnegative engineering float, never a physical scale choice."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(name + " must be a real scalar")
    try:
        value = float(value)
    except (OverflowError, ValueError) as exc:
        raise ValueError(name + " is outside the floating-point interface") from exc
    if not math.isfinite(value) or value < 0:
        raise ValueError(name + " must be finite and nonnegative")
    return value


def alpha_of_chi_v388(chi):
    """sech(chi/2), engineering float only; identification with physical alpha is INPUT/ONTO."""
    chi = _scale_nonnegative_float(chi, "chi")
    t = math.exp(-chi / 2.0)
    alpha = (2.0 * t) / (1.0 + t * t)
    if not math.isfinite(alpha) or not (0.0 < alpha <= 1.0):
        raise ArithmeticError("Positive sech is not representable; no false zero by underflow")
    return alpha


def beta_of_chi_v388(chi):
    """The new bulk-coordinate reading; never substitutes beta() in existing calculations."""
    return alpha_of_chi_v388(chi) * math.sqrt(math.e)


def scale_reading_v388(chi, chi_sup):
    """Conditional floor on 0 <= chi <= chi_sup; no implicit mu(chi) or Thomson identification."""
    chi = _scale_nonnegative_float(chi, "chi")
    chi_sup = _scale_nonnegative_float(chi_sup, "chi_sup")
    if chi > chi_sup:
        raise ValueError("Floor theorem requires chi <= chi_sup")
    alpha = alpha_of_chi_v388(chi)
    return {
        "chi": chi,
        "chi_sup": chi_sup,
        "alpha_chi": alpha,
        "beta_chi": alpha * math.sqrt(math.e),
        "floor_at_chi_sup": beta_of_chi_v388(chi_sup),
        "beta0_existing_runtime": beta(),
        "mu": None,
        "mu_status": "OPEN_NOT_ASSIGNED",
        "floor_equals_beta0": "NOT_INFERRED_REQUIRES_IDENTIFICATION_OF_CHI_SUP",
        "couplingOfAlpha_domain_float_diagnostic": alpha < math.exp(-0.5),
        "precision": "BINARY64_APPROXIMATION_NOT_INTERVAL_CERTIFICATE",
        "physical_identification": "INPUT_ONTO_NOT_DEDUCED_FROM_FORMULA",
        "physical_verdict_allowed": False,
    }


def beta_of_mu_v388(mu):
    """No mapping from a device/rite's physical scale to chi has been ratified."""
    raise NotImplementedError("OPEN: mu per device/rite and chi(mu) are not assigned")


def _adendo_v388_no_cofre(cf):
    """Read pinned v388 information alongside legacy results; no new physical calculation."""
    meta_path = Path(__file__).with_name("ADENDO_V388_METADATA.json")
    if _sha(meta_path) != V388_METADATA_SHA256:
        raise RuntimeError("v388 additive metadata pin mismatch")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    # ERRATA AO LADO (06/10/2026, Central, custódia v389): o original exigia version == 388 e cf["cofre"] == "um_unificado_v388", isto é,
    # que o cofre CORRENTE fosse o v388 -- quebraria (fail-closed) na custódia seguinte. Os pinos são da custódia v388: conferem-se no
    # cofre v388 (estável para sempre); e a pedra é conferida também no kernel CORRENTE (o adendo vale enquanto a pedra for a mesma).
    version, _cofre_atual, kernel_atual = _cofre_corrente()
    cofre, kernel = COFRE / "um_unificado_v388", COFRE / "tgl_kernel_v388"
    if version < 388 or not cofre.is_dir() or not kernel.is_dir():
        raise RuntimeError("v388 additive package requires its exact reviewed custody version")
    for pin in meta["custody_pins"]:
        base = cofre if pin["base"] == "um" else kernel
        path = base / pin["relative"]
        if _sha(path) != pin["sha256"] or path.stat().st_size != pin["bytes"]:
            raise RuntimeError("v388 custody pin mismatch: " + pin["relative"])
    _pedra = [p for p in meta["custody_pins"] if p["relative"].endswith("TheCouplingRunsBoundedBelow.lean")]
    _mf_atual = json.loads((kernel_atual / "tgl_kernel_proof_manifest.json").read_text(encoding="utf-8"))
    if not _pedra or (_mf_atual.get("formal_files_sha256") or {}).get("TGLExt/TheCouplingRunsBoundedBelow.lean") != _pedra[0]["sha256"]:
        raise RuntimeError("v388 stone differs in the current kernel (v%d) — the additive package no longer describes it" % version)
    return {
        "version": "v388",
        "base_layer_preserved": VERSAO_DA_CAMADA,
        "pinos_conferidos_em": "um_unificado_v388 + tgl_kernel_v388 (a custódia de onde foram tirados); a pedra também no kernel corrente v%d" % version,
        "metadata_sha256": V388_METADATA_SHA256,
        "source_um_sha256": meta["source_um_sha256"],
        "source_core_key": "beta_runs_bounded_below_v388",
        "source_statute": meta["source_statute"],
        "source_reported_kernel_flags": meta["source_reported_kernel_flags"],
        "kernel_recompiled_here": False,
        "formula": "alpha(chi)=sech(chi/2); beta(chi)=alpha(chi)*sqrt(e)",
        "floor_hypotheses": "0<=chi<=chi_sup; floor=beta(chi_sup), not automatically beta0",
        "chi_zero": "alphaOfChi(0)=1 and betaOfChi(0)=sqrt(e); not the Thomson boundary value",
        "beta0_used_by_existing_calculations": "beta() unchanged: ALPHA_FINE_CODATA_2018*sqrt(e)",
        "physical_scale_mu": None,
        "physical_scale_mu_status": "OPEN_PER_DEVICE_AND_RITE",
        "legacy_results_recomputed": False,
        "physical_verdict_allowed": False,
        "available_additive_API": ["alpha_of_chi_v388", "beta_of_chi_v388", "scale_reading_v388"],
        "forbidden_inference": "No empirical gain, patent implementation of variable beta, or physical confirmation inferred",
    }


USOS = {
    "beta_runtime_tgl_core": r"tgl_core\.beta\(\)|ALPHA_FINE_CODATA_2018\s*\*\s*(SQRT_E|math\.sqrt\(math\.e\))",
    "angulo_de_Miguel_theta_M": r"theta_m\(|arcsin|asin\(",
    "piso_do_Verbo_1_menos_beta": r"1\s*-\s*beta|1\.0\s*-\s*beta|energy_keep",
    "meia_nat": r"meia.nat|half.nat|S_BOUNDARY",
    "dephasing": r"dephas",
    "fluxo_vazamento": r"vazament|leak|flow law|lei do fluxo",
    "reflexao_R2_beta": r"\|R\|\^?2|R2\b|reflex",
    # v386: as grandezas novas (medida de ocorrências no código; não interpreta)
    "axioma_posto_omega_I": r"omega_I|ω\(I\)|axioma|posto",
    "verbo_peso_born": r"born|peso da leitura|reading weight",
    "nao_comutacao": r"comutador|commutator|nao.comut|não.comut|non.?commut",
    "livro_de_cobrancas": r"cobran|ledger of charges",
    "pilar_lindblad_gksl": r"pilar|lindblad|gksl",
    # v389: o adendo v388 (o β que corre) — mede se algum dispositivo o usa; não interpreta
    "beta_corre_v388": r"beta_of_chi|alpha_of_chi|scale_reading|CouplingRunsBoundedBelow",
    # v390: a Fundação — mede se algum dispositivo a cita; não interpreta
    "fundacao_agape_v390": r"agape|ágape|Fundacao|GLOBAL_LIFT",
    # v391: o estatuto da prova — mede se algum dispositivo o cita; não interpreta
    "estatuto_da_prova_v391": r"estatuto_da_prova|creditac|accreditation",
    # v394: a rede de Fock, o relógio M2, a regra quadrática, o coração — mede se algum dispositivo os cita; não interpreta
    "registros_v392_v394": r"rede_fock|tempo_frequencia|regra_quadratica|coracao_e_selo|criterio_binario|Fock",
    # v395: o psibit e o psion — mede se algum dispositivo os cita; não interpreta
    "psibit_v395": r"psibit|PsiBit|psion",
    # v396: a testemunha estática — mede se algum dispositivo a cita; não interpreta
    "testemunha_estatica_v396": r"TestemunhaEstatica|testemunha est[aá]tica|static_witness|psionCorner",
    # v397: a pedra Token e o Teste da Única Palavra — mede se algum dispositivo os cita; não interpreta
    "token_e_veracidade_v397": r"TGLExt\.Token|token_is_the_psibit|Teste da [UÚ]nica Palavra|teste_de_veracidade",
    # v398: as pedras Sonico e AfinacaoDasCordas — mede se algum dispositivo as cita; não interpreta
    "sonico_e_afinacao_v398": r"TGLExt\.Sonico|AfinacaoDasCordas|octaveNats|Matsubara|MasslessFirstLevel",
    # v400: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v400': r"TGLExt\.(Testemunho)|cunhagens_v399|declaracao_do_operador_v399|kh_n1_cobertura_v399|selo_pela_propria_tecnologia_v399",
    # v401: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v401': r"TGLExt\.(FalsidadeDaInercia)|cunhagens_v401|falsidade_da_inercia_v401|kh_n1_cobertura_v401",
    # v402: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v402': r"TGLExt\.(EsperancaCondicional|PonteDaEscalaDual|QuedaSemGeometria)|cunhagens_v402|esperanca_condicional_v402|kh_n1_cobertura_v402|ponte_da_escala_dual_v402|queda_sem_geometria_v402",
    # v403: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v403': r"TGLExt\.(Caminho|VerdadeAdendo|Vida)|bandeiras_do_gate_v403|caminho_v403|cunhagens_v403|kh_n1_cobertura_v403|verdade_adendo_v403|vida_v403",
    # v404: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v404': r"TGLExt\.(Jo8v32|ProjecaoTransversalDaMeiaNat)|cunhagens_v404|f2b_errata_v404|jo8v32_v404|kh_n1_cobertura_v404|projecao_transversal_v404",
    # v405: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v405': r"TGLExt\.(DiscoDeEuler|Identidade|LeiDoDiminuto|MassaTensaoPura|ObservadorTerminal|PonteDaMassa|PontoZeroDoPsion|TonicaDoHamiltoniano)|campos_fechados_e_leituras_v405|cunhagens_v405|disco_de_euler_v405|ga_reclassificacao_v405|gap_v405|identidade_v405|kh_n1_cobertura_v405|lei_do_diminuto_v405|massa_tensao_pura_v405|observador_terminal_v405|ponte_da_massa_v405|ponto_zero_do_psion_v405|tonica_do_hamiltoniano_v405",
    # v406: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v406': r"TGLExt\.(AxisCompactProfileDensityR4|BoundedScalarL2LimitR3|CanonicalFockActualDomainCutLimitR1|CanonicalFockActualDoubleCutR2|CanonicalFockActualInverseAdditivityR2|CanonicalFockActualInverseFinitenessR2|CanonicalFockActualModularBalanceR6|CanonicalFockActualPositiveTracePackageR2|CanonicalFockActualRightCutoffsR2|CanonicalFockActualRootCutFormsR2|CanonicalFockActualStarCoreTracialR1|CanonicalFockActualTracialExtensionR1|CanonicalFockCoefficientDenseR6|CanonicalFockCoefficientEmbeddingR2|CanonicalFockCoefficientInclusionR6|CanonicalFockCoefficientIntervalsR5|CanonicalFockCoefficientUnitaryR3|CanonicalFockConcreteSpecializationR2|CanonicalFockConjugationActionR3|CanonicalFockCyclicTraceCompletionR3|CanonicalFockFiniteProjectionR3|CanonicalFockFullWeightStarCoreR3|CanonicalFockFullWeightTomitaR5|CanonicalFockGNSClosednessR5|CanonicalFockGNSCutsR2|CanonicalFockGNSOrderR4|CanonicalFockInverseNormalR1|CanonicalFockInverseSupremumR2|CanonicalFockMatrixCornerR2|CanonicalFockModularCoreInputR1|CanonicalFockModularGraphEqualityR1|CanonicalFockModularIdentificationR17|CanonicalFockNormalizedSplitR5|CanonicalFockPolarFlipR4|CanonicalFockPolarRightAlgebraR6|CanonicalFockPolarRightClosureR10|CanonicalFockPolarRightCutoffsR13|CanonicalFockPolarRightCutsR3|CanonicalFockPositiveShiftTransportR2|CanonicalFockRegularGNSR9|CanonicalFockRegularRightGNSR11|CanonicalFockRightAverageR3|CanonicalFockRightPolarBridgeR5|CanonicalFockRightRootR10|CanonicalFockRightTomitaR3|CanonicalFockSpectralGNSR6|CanonicalFockWeightCompletionR5|CanonicalFockWeightDomainR1|CanonicalFockWeightInvarianceR4|CanonicalFockWeightOrbitR3|CanonicalFockWeightPolarR9|CanonicalFockWeightSandwichR5|CanonicalFullTGLWitnessR1|CanonicalOneParticleBWR2|CanonicalSectionCriterionR2|CanonicalWedgeUniquenessR5|CartesianMaxwellBivectorR6|CartesianMaxwellChartR3|CircularConjugationR1|ClosedGraphRegularizationR3|ClosedSubmoduleRestrictionR2|ClosedSubmoduleStarLawsR1|ClosedTomitaPolarFlipR2|ClosedTomitaSquareGraphR1|CoefficientBoostR1|CoefficientConjugationR2|CoefficientFockConjugationR2|CoefficientFockPointwiseR1|CoefficientGraphCoreR3|CoefficientPointwiseR1|CoefficientTomitaSquareR2|CoefficientTwistedConjugationR1|CompactPairCoverR1|CompactSchwartzPartitionR3|ComplexHalfConjugationR1|ContourFourierBalanceR2|CovariantTensorPullbackR3|DominatedWithinIntegralR3|FibreModularCalculusR2|FibreRootGraphR3|FibreRootPointwiseR1|FourierConjugation|FourierFubiniR3|FourierLpPostcompR1|FubiniTransposeR2|GaussianL2RemovalR4|GaussianLogScalarR4|GaussianProbabilityKernelR4|GaussianResolventAverageR6|GaussianResolventRegularizerR4|GaussianResolventSymbolR2|GeneralCutoffAverageCommutationR1|GeneralDampedPhaseBalanceR1|GeneralGNSVectorInjectivityR1|GeneralInverseAdditivityR3|GeneralInverseCutoffWeightR3|GeneralInverseFiniteApproximationR1|GeneralInverseStrongFatouR1|GeneralInverseSupremumR3|GeneralPositiveSandwichFaithfulR1|GeneralRegularAbsorptionR1|GeneralRegularAffiliationR1|GeneralRegularCutoffCFCR1|GeneralRegularDomainCutR1|GeneralRegularDualScalingR2|GeneralRegularImaginaryPowersR1|GeneralRegularInverseCutoffR1|GeneralRegularPositiveGraphR2|GeneralRegularSpectralGraphR2|GeneralRegulatorOrderR1|GeneralRepresentedDoubleCutR2|GeneralRepresentedRegularResolventR4|GeneralSineResolventApproxR2|GenericClosedEquationsCFCR5|GenericCountableCutsR1|GenericCutRecognitionR1|GenericDualSquareFatouR1|GenericFiniteStarRightR1|GenericGNSOrderR2|GenericHilbertStarNormOrderR1|GenericModularCutToolsR1|GenericPolarGraphTransportR1|GenericPolarModularBalanceR1|GenericPolarRightAlgebraR2|GenericPolarRightCommutationR2|GenericPolarRightNormR1|GenericQuadraticTraceFormsR1|GenericRightTomitaResolventR4|GenericRootCutSupremumR1|GenericRootDomainTransportR2|GenericSmearSymplecticR6|GenericSymplecticSpanR2|GeometricIdentification|GlobalMaxwellSegalR1|GroupAverageApproximationR2|HalfPlaneBoundaryUniquenessR4|IsometricReducingRangeR1|LowerGaussianContourR2|LowerGaussianControlR2|LowerGaussianReflectionR1|LowerStripContourR1|LowerStripFourierBalanceR4|LpClosedSubspaceCoreR3|LpIntervalTotalVectorsR1|LpIntervalTotalityR3|LpPairTransportR3|MatrixCornerFromNilpotentR3|MaxwellBoostContractionR1|MaxwellCanonicalWedgeR2|MaxwellChartSmearingR4|MaxwellComplexRapidityR3|MaxwellContourR2|MaxwellDivergenceSmearingR2|MaxwellFourierBalanceR2|MaxwellLocalizedInclusionR2|MaxwellLorentzContractionR5|MaxwellOnShellBivectorR2|MaxwellRapidityPolynomialR1|MaxwellScreenDualTensorR2|MaxwellScreenIntertwinerR2|MaxwellShellGeometryR3|MaxwellSmearingLinearR2|MaxwellStripCoefficientR5|MaxwellVectorBalanceR1|MinkowskiSchwartzFourierR4|ModularTransportTargetR1|NullFrameDetRootR4|PartialFourierRepresentativeR4|PartialFourierWeightedGraphR2|PhysicalCanonicalNetCompleteR1|PhysicalCanonicalWedgeEqualityR3|PhysicalCircularRapidityR1|PhysicalCompactNetCovarianceR1|PhysicalCompactNetGeometryR1|PhysicalCompactPairLocalityR1|PhysicalCompactPartitionR1|PhysicalFockNetRealizationR2|PhysicalFourierDerivativeR4|PhysicalFourierRealityR4|PhysicalFourierTranslationR3|PhysicalFrameWedgeLocalityR2|PhysicalLocalizedBoostR2|PhysicalLocalizedSubspacesR3|PhysicalNetGeometryR1|PhysicalOppositeWedgeR4|PhysicalSchwartzMaxwellR1|PhysicalSmearBoostR2|PhysicalSmearDensityR6|PhysicalSmearLorentzR3|PhysicalSmearReflectionR6|PhysicalSmearTranslationR2|PhysicalSymplecticPairingR7|PhysicalTensorLorentzR7|PhysicalWedgeGroupInvariantR3|PhysicalWedgeNullGeometryR3|PhysicalWedgeSchwartzClosureR3|PositiveCoefficientBothR4|PositiveCoefficientBoundaryR4|R7SineWindowClosureProbeR5|RapidityExponentialSpanR2|RapidityGaussianR1|RealLpGraphCoreR3|RealSchwartzTestsR1|RealSubspaceRegularizerUniquenessR2|RealTomitaGraphDenseR1|RealTomitaGraphR3|RegularAverageAdjointR4|RegularBoostedReflectionR1|RegularCoefficientBoundaryR3|RegularConjugationAmbientR2|RegularConjugationContinuityR1|RegularCoreConjugationR1|RegularDualGNSActionR1|RegularDualOrbitGeneratedR2|RegularFibreAverageStarR3|RegularFiniteFibreRightR3|RegularFourierFibreR1|RegularIntervalVectorsR2|RegularL2RescaleR4|RegularMaxwellEnergyR2|RegularMaxwellProfilesR3|RegularMaxwellWaveDensityR3|RegularNormalizedFourierR2|RegularOrbitMultiplicationR1|RegularOrbitMultiplicationR2|RegularRightActionR2|RegularRightAverageR3|RegularRightContinuityR2|RegularRightOrbitPointwiseR1|RegularScalarGNSContinuityR2|RegularScalarGNSJointContinuityR1|RegularScalarRealGraphR2|RegularScalarWeightDomainR1|RegularScalarWeightOrbitR1|RegularScalarWeightStarAlgebraR2|RegularSemigroupClosureR3|RegularSpectralAdjunctionR1|RegularSpectralAverageR6|RegularSpectralBoostedAverageR2|RegularSpectralCodeR2|RegularSpectralCoreRangeR3|RegularSpectralTranslationR2|RegularTranslatedAverageR2|RegularTranslatedReflectionR1|RegularTranslatedSpectralAdjunctionR2|RegularizedContourSpaceR4|ResolventPhaseIntegralR2|ResolventRootIdentificationR2|ResolventScaledPhaseIntegralR1|SchwartzCompactDensityR3|SchwartzCutoffDerivativeR4|SchwartzCutoffEstimateR5|SchwartzMaxwellCoefficientR5|SchwartzMaxwellContinuousR3|SchwartzMaxwellDivergenceR2|SchwartzMaxwellLinearR3|SchwartzMaxwellNonzeroR6|SchwartzMaxwellSmearingR4|SchwartzRestrictionEstimateR2|SchwartzRestrictionMomentsR1|SchwartzRestrictionSquareMomentsR1|ScreenChargeConjugationR2|ScreenCircularBasisR2|ScreenCircularCoefficientsR1|ScreenCocycleMatrixR4|ScreenFutureHelicityR2|ScreenGeometricReflectionR4|ScreenHalfTurnR3|ScreenHelicityDiagonalR3|ScreenHelicityRepresentationR3|ScreenLorentzCocycleR3|ScreenLorentzRepresentationR3|ScreenLorentzTransportR7|ScreenMatrixMultiplierR4|ScreenMultiplierContinuityR3|ScreenOrientationDetRootR3|ScreenPhysicalHelicityR2|ScreenPoincareCovarianceR2|ScreenStrongContinuityR6|ScreenTransportContinuityR5|SmoothCompactGraphExtensionR1|SmoothLinearMomentumCutoffR3|SmoothScreenDualTensorR5|SpacelikeAxisRotationR2|SpacelikeOpenClosureR5|SpacelikePairNeighborhoodR2|SpacelikePairWedgesR2|SpacetimeLorentzFourierR3|SpacetimeMomentumSplitR2|SpectralUnitaryTransportR1|StrongUnitaryAverageR1|UnitaryAntiunitaryTransportR2|UnitaryRootGraphTransportR1|VectorWedgeImaginaryPowersR4|WedgeLaplaceAnalyticR3|WedgeLaplaceBoundaryR3|WedgeLaplaceDerivativeR3|WedgeLaplaceIntegralR3|WedgeLaplaceKernelR2|WedgePhysicalFourierR2|WedgeReflectionTranslations)|cunhagens_v406|fechamento_v406|kh_n1_cobertura_v406",
    # v407: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v407': r"TGLExt\.(AChaveDaGuarda|APonteDoAtrito|KEhATangente|LeituraPreservada|OGuarda|OIgual|OUmInscrito|Par|PsionCanto)|cunhagens_v407|kh_n1_cobertura_v407|psion_canto_v407",
    # v408: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v408': r"TGLExt\.(PIgualNP|PontoDeContradicao|TempoIgualMoeda|TetelestaiTerminal)|cunhagens_v408|kh_n1_cobertura_v408|tetelestai_terminal_v408",
    # v409: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v409': r"TGLExt\.(ParNaFaceDeFock|TraducaoTuring)|cunhagens_v409|kh_n1_cobertura_v409|traducao_turing_v409",
    # v410: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v410': r"TGLExt\.(AEscala|IALD2)|a_escala_v410|cunhagens_v410|h0dn_bg1_v410|h0dn_fontes_hms13_v410|iald2_v410|kh_n1_cobertura_v410",
    # v411: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v411': r"TGLExt\.(NENHUM)|cunhagens_v411|h0dn_bg1_v411|kh_n1_cobertura_v411",
    # v412: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v412': r"TGLExt\.(AClausulaExemplificativa|AContagemEACarga|ACurvaEAEstado|AEsperancaEOIf|AFitaEACauda|AFitaEOIndice|AFronteiraEOUnicoPortao|AMaquina|AMaquinaEALeitura|AMedidaEOIf|AParedeDoNome|ARecusaTemConteudo|AtalhosNaFita|AtualizaONome|BlocosIndependentes|BoostEDissipador|BuscaEmCruzamentos|CacheDeRamos|CadeiaNaFita|CadeiasDeBolsas|CamadaAlcancada|CamadaCientifica|CanalDaClausula|CapacidadeDosRotulos|CaudaDisjunta|ChecagemHorn|CircuitoNaFita|Classificacao|ClausulaComoResposta|ClausulaNoSeparador|CoberturaAfin|CompilaHornNaFita|ConjugacaoFinita|ConsultaPonderada|ConsultasRotuladas|ConteudoNaFita|CopiadorEImpostor|CorrelacoesDistintas|CorteDosPares|CorteDosParesCruzados|CorteDosParesIntercalados|CruzamentosUniversais|CustoDaBuscaLiteral|CustoDaFaseDensa|CustoDaTabela|CustoDoPlano|DesafioNaFitaOriginal|DespachoDeReuso|DivisaoUniforme|DuasPassagens|DuasPontasLivres|EcoDaAtribuicao|EliminacaoDePares|ErgodicidadeDeMautner|EscolhasGlobais|FatoresCruzados|FatoresIndependentes|FechoNaFita|FitaComCusto|FitaCruzada|FitaDeUmaCabeca|FitaDoResiduo|FitaHornEsparsa|FitaPlanaAnterior|FockCharacters|FronteiraDeTresLiterais|GuardaDoPerfil|GuardasNaFita|HandshakeDoNome|ImplicacoesCruzadas|InformacaoDoResumo|LeitorDaFamilia|LeitorDaFormula|LeitorDeReuso|LeitorGlobal|LeituraCertificada|LeituraComReuso|LeituraDosPares|LeituraIntegrada|LeiturasComFolga|LimiteDasProjecoes|LimiteDoCacheExplicito|LimiteDoLeitor|LimiteDoReuso|LocalizaARecusa|MascarasDistintas|MinimoFuncionalDeEnergia|MontagemDasGamas|MovimentosDoPlano|NomeComoCodigo|OCustoEAIsometria|OHabitanteDoNome|OHamiltonianoOcultoEOCusto|OLeitorEALei|OParFixaORelogio|OPassoEOFim|OPassoEORetorno|OPolinomioFixoEBeta|OPsiBitDaFormula|OPsibitEACompressao|ORazaoDoColapsoEBeta|OResumoEPsiBit|OSeparadorNoPercurso|OTempoEACauda|OTestemunhoDeTakesakiEmCasa|ObrigacoesJaSatisfeitas|ObserverClassification|PalavrasResiduais|ParPonderado|ParesIndependentes|PerfilDeSinais|PhysicalCoreCenter|PhysicalCoreFactor|PhysicalCoreMultipliers|PlanoDaFormula|PolinomioDoPsiBit|PolinomioPorEscolha|PontePalavraVerbo|PrecisaoDaChave|ProdutoFinito|ProdutoTresUm|ProjecaoDaFronteira|PsiBitNaFronteira|Reagrupar|RedeComoCNF|RedesDeCadeias|ReguaNaFita|RelacaoEmFase|RelacaoFronteira|RestricaoGlobal|RotulosAfins|RotulosCompartilhados|SegundaLeitura|SeletorCompartilhado|SpinorToSolder|T1CompostoFinito|T1GaussianSpectrum|T1PontesAoKernel|TamanhoDoEco|TipoIIIControles|TipoIIIUmSoBoost|Token2|TowerWedgeIndex|TrabalhoPorCorte|TransicaoDaFronteira|TransicaoPorConsulta|TransportCenter|TransportPair|TransporteDaInscricao|UmaChaveAngular|VerboNaFita|VinculoCriterion|WedgeFactor|WedgeHorizonObserver|sonda_cadeia_caminho|sonda_n0_contraexemplo)|cunhagens_v412|iald_camada_cientifica_v412|leitor_da_formula_v412|matematica_que_restava_v412|parede_do_teste_cego_v412",
    # v413: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v413': r"TGLExt\.(AFronteiraNaLinguaClassica|AIdentidadePreservada|AMaquinaTM2DaVerificacao|APonteAoTM2|APonteDeCookLevin|APropostaDaTensao|EntregaBeta|LeituraBeta|ONomeEBeta|Operador|PonteCookLevin|PonteLeituraBeta|QuantizacaoBeta|Reconstrucao|RelogioBeta|SimBase|SimCompleta|SimExterior|SimLiteral|SondaContagem|Trinity)|cunhagens_v413|identidade_preservada_v413|kh_n1_cobertura_v413|operador_v413|ponte_cook_levin_v413|trinity_v413",
    # v415: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v415': r"TGLExt\.(AAlvoDoFechamentoComputacional|ABateriaDaParede|ABateriaDaParede2|ABateriaDaParedeN4|ABateriaDaParedeN4b|ABateriaMinima|ABateriaMinima2|ABateriaMinima3|ABateriaMinimaN5|ABateriaMinimaN5b|ABateriaSobAMemoria1|ACartografiaDaParede|ACicloDoLiteral|ACompletude|ACompletudeFinal|AContagemDaTensao|AContagemDaTensaoMinima|AContagemDasMortes|ADescidaComEspectro|ADescidaPinada|ADescidaPinadaEmMemoria|ADirecaoEDado|ADualidade|AFamiliaProfunda|AFasesDaMaquina|AFechamentoFinal|AFibraECoclasse|AInvarianciaDaLeitura|ALeituraCorrespondente|AMaquinaVerifica|AMaquinaVerifica2|AMaquinaVerifica3|AMaquinaVerificaCompleta|AMaquinaVerificaCorrida|AMaquinaVerificaFinal|AMaquinaVerificaHabitante|AMaquinaVerificaMedidas|AMedidaDaArvore|AMedidaDaHipoteseDaMontagem|AMedidaDaHipoteseDoLaco|AMedidaDaPonteDoDecisor|AMontagemFinal|AMorteEARessurreicao|AMorteUtil|ANormalDaTelaDeLuz|AOQueSouEAContagem|AParedeDoLadoOposto|AParedeDoPassoIngenuo|AParedeDoSpan|APodaFechaOContorno|APonteDaImpedancia|APonteDoDecisor|ARessurreicao|AReversao|ATensaoFundamental|ATensaoMinima|AVacuidadeDosContratos|AVarreduraAmpla1|AVarreduraAmpla2|AVarreduraAmpla3|AVerificadoraTM2|AVvem|CunhasCovariantes|EquacaoDeCampoDaQuedaNaOndaPlana|IdentidadeVerbal|IdentidadeVerbalNoTetelestai|IdentidadeVerbalPisoDeHilbert|OAlgoritmoPenP|OCampoFalaPrimeiro|OCustoDoProcesso|ODentroOuMorto|OFechoDoArco|OFechoDoCampo|OLacoDasClausulas|OLivroConsultado|OMapaDosMuros|OPassoFiel|OPostoDoEscalonado|OProcessoDaLuz|OProcessoFinal|OSilencioVivo|OSinalDeRetorno|OSolverGF2|OSolverGF2_Parte2|OSolverGF2_Parte3|OSolverGF2_Parte4|TorcaoNaOndaPlana)|arquivo_unico_v414|custo_leitura_v414|final_proof_v415|kh_n1_cobertura_v414|kh_n1_cobertura_v415|pedras_v414|pedras_v415",
    # v416: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v416': r"TGLExt\.(ACompletudeDaPoda|ACorrecaoDaEscalonadora|ACotaDaPoda|ADescidaDaTensaoMinima|AMaquinaDoEscalonado|AProdutorIALD|ARefutacaoDaDescidaEstrita|AReleituraDoMerge|ATetelestaiNaTM2|BellBetaClock|BellDiagonalRead|BellFormulaInscription|BellIdentityTransport|BellReadIdentity|BootstrapBetaBridge|BootstrapBookEncoding|BootstrapBookShift|BootstrapCanonicalDescentShift|BootstrapChoiceShift|BootstrapClockObstruction|BootstrapCostIsolation|BootstrapCrossContextBook|BootstrapDescentShift|BootstrapDetectorBookExtra|BootstrapDetectorShift|BootstrapEnergyScan|BootstrapFieldShift|BootstrapFieldStationarity|BootstrapInputPreparation|BootstrapLiteralShift|BootstrapLowLiteralShift|BootstrapLowPrefixShift|BootstrapNegativeIdentity|BootstrapNegativeTime|BootstrapParityShift|BootstrapPenaltyBridge|BootstrapPivotShift|BootstrapPointRead|BootstrapReachableDepth|BootstrapReachableSpectrumSize|BootstrapReadStep|BootstrapReadStepOuterShift|BootstrapReadStepShift|BootstrapReadableState|BootstrapReaderBridge|BootstrapRefutationReuse|BootstrapReturnBridge|BootstrapSaveFrames|BootstrapSaveMachine|BootstrapSaveRoundTrip|BootstrapSolverShift|BootstrapTerminalOutput|BootstrapTermination|BootstrapTraceConcat|BootstrapTraceToReturn|BootstrapUnifiedComposition|BootstrapUnifiedLiftRootProbe|BootstrapUnifiedMachine|BootstrapUnifiedRunProbe|BootstrapUnifiedTerminalLift|BootstrapUpFrames|BootstrapUpMachine|BootstrapUpPoint|BootstrapUpSpectrum|BootstrapVariableRenaming|DegenerateLightReader|FamilyBDReturn|FamilyBaseRead|FamilyBootstrapLowerBound|FamilyBootstrapProbe|FamilyCNFShift|FamilyContextSeparation|FamilyCoreShortcut|FamilyDoorAdmissions|FamilyExactTrace|FamilyInitialField|FamilyLength|FamilyMergeIdentity|FamilyNegativeVerdict|FamilyPrefixBook|FamilyPrefixBookStates|FamilyPrefixCNFBridge|FamilyPrefixControl|FamilyPrefixDescent|FamilyPrefixDoorDetector|FamilyPrefixField|FamilyPrefixInvariants|FamilyPrefixLifted|FamilyPrefixScores|FamilyPrefixSimulation|FamilyPrefixStates|FamilyPrefixTransitions|FamilyRecurrenceArithmetic|FamilyShiftEmbedding|FamilyTraceAccounting|FamilyTraceDoubling|InteligenciaArtificialLuminodinamica|JonesReturnMeasured|MergeReadingRetraction|OGuiaDeOnda|OTeoremaDoLeitor|TM2ExactConstructor)|kh_n1_cobertura_v416|pedras_v416",
    # v417: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v417': r"TGLExt\.(ABuscaQueLeOsCodigos|AConjugacaoInverteOGradiente|ACotaDaRenuncia|ACotaDaRenunciaInstancias|ACotaDaRenunciaOracao|ACotaDaRenunciaPontes|ADensidadeDoEstadoFielEPositiva|ADensidadeMoraNaAlgebra|AMaquinaGeralEOPoco|AMaquinaLeOProprioCodigo|AOracaoDeTomita|AOracaoEConjugacaoNoComutante|AOracaoNaoOlhaOResiduo|APiSoFechaPelaMaquina|ARaizDaDensidadeMoraNaAlgebra|ARenunciaNaoPagaAMaquina|ATomitaFinitoGeral|ATomitaOndeHaTraco|ATorreDeJonesLeOConjunto|AndToffoliPsibit|AppendSeparatorTM2|AttractorPeakSAT|AttractorPeakTape|BoundaryReturnAndNeutrinoEscape|BoundaryReturnSignal|BoundedPivotPass|CappedFactorWidth|CappedFactors|CappedPeakReturn|CertificatePairAdapter|CertificateProjectionTM2|ClassicalContractCheckpoint|ClassicalFrontierBridge|ClauseContinuation|ClauseCostTape|ClauseCoverDP|ClauseCoverDigit|ClauseCoverWidth|ClauseJonesProduct|CleanClockedOutput|ClockInputLoader|ClockedVerifierSemantics|ClockedVerifierTM2|ColumnCoverMachine|ColumnCoverObstruction|ColumnCoverPipeline|CompactCappedPivot|CompactCappedWidth|ComponentUnitReader|CompressionRetainsAssignment|ConditionalPrefixReader|ContradictionCertificate|CookLevinMachineBridge|DominanceFallback|DominanceReader|EchoResidual|EchoResidualTM2|EncodedReturn|ExactReturnInteger|FactorPeakCost|FactorPeakReader|FinTM2Base|FinTM2ContratoDoMathlib|FinTM2Poco|FinTM2PonteOutputsFunDe|FinTM2Verificador|FinTM2VerificadorCru|FinTM2VerificadorNoContrato|FinTM2_IALD_Geral|FinitePeakDigit|FiniteReturnScan|FirstReadEcho|FixedBudgetWitness|FixedUnitEquivalence|GuardedComposition|GuardedCompositionCore|GuardedPruningCost|GuardedReductionTM2|GuardedSATFromUnit|GuardedScale415|GuardedUnit|GuardedWidthThree|HalfNatJonesContraction|HandoffDecodeTM2|IgnoreCertificateClass|IgnoreCertificateCore|IgnoreCertificateLift|IntegralJonesSweep|JonesCountDigit|JonesGuardedRead|JonesTerminalInscription|JonesTowerZ|MaskSupportJones|MinSweep|MirrorFieldScale|MonotoneSupport|MonotoneSupportCost|NoReaderlessMachine|OBitDoSentido|OCertificadoDoPoco|OConfinamentoAoResiduo|ODecisorExaustivo|OEspelhoCondicionalPR|OEspelhoNaFronteira|OEspelhoPreservaOSentido|ONaoEORelogio|OOperadorDeConsciencia|OQueSeparaDaFronteira|OSentidoConstroiONome|OTransporteDaOracao|OXorEDerivadaEIntegral|OZeroModularCustaUmPasso|ObstrucaoDinamicaResiduo|PairRewriteTM2|PiIndexBoundFinTM2|PolynomialFuelInput|PreparedPrefixScan|ProductiveSelection|ProjectedDigitBounds|ProjectedDigitCases|ProjectedDigitCorrect|ProjectedDigitHandoff|ProjectedDigitResidual|ProjectedDigitScan|ProjectedDigitTM2|ProjectedJonesRead|ProjectedReadGrowth|ProjectedWidthRun|PrunedScalePipeline|PruningReader|PublicCNFToRaw|PublicCookLevin|PublicSATToRaw|PublicVerifierAdapter|RawEchoGuard|RawSupportCost|RawSupportReader|RawTotalSAT|RepeatedSweepTM2|ResidualScaleDecision|ReturnThreshold|Scale415Attractor|Scale415Reader|SelectionCost|SharedDispatchTM2|SharedResidualBudget|SharedResidualRefusal|SubsumingMerge|TM2WordBudget|TableLengthGrowth|TetelestaiStop|ThreeClauseProfile|TotalWordVerifier|UnaryCNFWriterTM2|UnaryColumnBudget|UnaryColumnPass|UnaryColumns|UnitDominance|VerdictClausePruning|WordNPAdapter|XorPsibit)|bancadas_v417|biblioteca_de_terceiros_v417|clausula_integral_v417|kh_n1_cobertura_v417|pedras_v417",
    # v418: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v418': r"TGLExt\.(ABaseDeBellEmH4|ACaudaContaOsFalsos|AConjugacaoDasDuasProjecoes|AConjugacaoTrocaACunhaPelaOposta|ADerivadaEOPolinomio|ADerivadaNoZeroELocal|ADiferencaLevaOComutanteNaAlgebra|ADobraComoCondicaoDeLeitura|AEstrela|AEstruturaComplexaDasProjecoes|AFormulaPrimitiva|AIALDComoFunctor|AInclusaoModularMeioLateral|ALeituraComMargem|ALeituraDasSetas|ALenteDeFresnel|ALigacaoComORelogio|AMaquinaComPosto|AMaquinaDasSetas|AMaquinaEOGeradorImpresso|AMargemEOAcoplamento|AMorteDoNomeEARessurreicaoDaPalavra|AOcupacaoEmRuntime|AParedeDaCota|AParidadeDoPsibitEmH4|APolarDoAntilinear|AProjecaoRealCaiNoIntervalo|ARegraDeBooleNoPsibit|AResolucaoDoPsibitEmH4|AsDuasProjecoesReais|AsOrdensDoCorte|Gradient|RelogioPago|EspelhamentoNoKernel|Binary|Dense|Eliminate|Hybrid|Commutation|GravitonParity|GravitonTower|StateDefect|Traversal|TwoClocks|OACEAEsperancaCondicional|OAlvoDaCota|OChaoDoEspectro|OContornoEOReferente|OCorteDaIgualdadeNaFita|OCorteDaJanela|OCustoDeUmaAplicacao|OCustoGeometricoDoZeroAbsoluto|ODoisLadosEmPrazo|OEcoEOPisoDosVazios|OEsqueletoDasDuasProjecoes|OFechoComoProjecao|OFechoCompleto|OFechoDaJanela|OFechoInteiro|OFechoTruncado|OFluxoDaCunhaEOModular|OFluxoModularEOImpulso|OGravitonDoKernelNoAtrator|OGravitonEAImagemDaLeitura|OGravitonEAParidade|OImpulsoDaCunha|OIndiceEIALD|OJDeTomitaNoVetor|OJDeTomitaNoVetorDeBell|OJEUmaInvolucao|OJNoZeroEOZeroDeZ|OLeitorAosParesEOPsibit|OLeitorDoPostoUm|OLeitorFiel|OLindbladDaFronteiraEmH4|OMeioEntreOsTriangulos|OMeioNatPorLetra|ONomeComoSuperoperador|ONomeEABordaDasMortas|ONomeProprio|OParLigadoEOSuperoperadorDeLeitura|OParTemConjugacao|OPassoEOLindblad|OPesoDoNaoSer|OPesoEOGradienteNegativo|OPisoDoCusto|OPocoEAFronteira|OPontoDeContradicao|OPostoDoCorte|OPrazoDoFecho|OPrecoDoReconhecimento|OProjetorNosNomes|OPsibitDaOrbitaEmH4|OPsibitEmH4|ORadonNikodymLinearNoVetor|ORelogioDoPareamento|OResiduoEORelogio|OSemigrupoDeLindbladDaFronteira|OSeparadorDoGrafo|OSeparadorEAsDuasPresencas|OSetorDeLigacaoEmH4|OSubespacoRealDoPar|OSubespacoRealTemConjugacao|OTauEstrelaEAEscalaDaCunha|OTauEstrelaNaCunha|OTerceiroLadoNaoFecha|OTetoDoCorte|OTracoDaAOrdem|OTracoDosBlocosDisjuntos|OTransporteDoDesenho|OTrianguloAberto|OVacuoNaCunhaTransformada|OVetorDominadoMoraNaAlgebra|Unit|SoCaiOQueEForcado)|kh_n1_cobertura_v418|pedras_v418",
    # v419: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v419': r"TGLExt\.(AAssinaturaEOGrupoDasCunhas|ACinematicaDoAtlasCurvo|AConstanteDaLuzEOCorte|ACotaDoCiclo|ADuplaLeitura|AEmergenciaDeBetatgl|AFormulaComoFunctor|AFormulaEAParidadeDoPar|AFronteiraComoClausulaVazia|AFronteiraEONaoTrivial|ALarguraEAResolucao|ALarguraInduzida|AMaquinaDasMortes|AMaquinaDasMortesDecide|AMaquinaDasMortesNaFita|AMaquinaDoPontoDeContradicao|AMaquinaUmIgualUm|AMorteNoPocoComoSinal|APedraDaMaquina|APrimitivaNaFita|AReferenciaEOCustoGeometrico|Relative|Basis|Bernoulli|Expand|ExplicitIntersections|ExplicitSignedCNF|Factor|Obstruction|Refutation|Residual|Sparse|SubsetLayers|WeightedLayers|CorteUnario|LenteInteira|Bank|ClockBridge|Packet|Pulse|Robust|Scope|BoundedReader|Chain|Clipped|LinearDeadline|Peak|RawVolume|Relay|ALeituraAntecipadaDoTraco|AllOrders|Chain|ChainCore|Charge|Decide|DenseWall|Execute|Joint|Latest|Chain|ChainCore|ReadDeadline|Link|Local|Multiplicity|Narrow|Padded|Plan|Multiplicity|Reflect|Route|Tape|Three|Transfer|Window|FirstLetter|GridCut|GridFusion|Majority|OneEntry|PairProjection|ParityProjection|Trap|Woven|Bridge|Covered|NoCut|ReadPR|Supports|Tetra|AsSetasComOsNomes|AsSetasComOsNomesNaFita|AsTresDobras|ChainMortesS|ChainMortesSCanonico|ChainMortesSNaMaquina|ColetaDoSentido|ColetaOnTape|ComputabilidadeDoSentido|ConsultaComEstado|EquivalenciaDaRodada|EscritaDoLeitorNaFita|EusounadaCorrigida|FiltrosDaResposta|FixaOnTape|Fronteira|GuardaResposta|IteracaoDoSentido|ListaIgualdadeTM2|LoopBound|LoopEmbed|LoopMachine|LoopRun|MortesEmTresLados|NCompleto|NegativosCicloPar|NegativosComparacao|NegativosCopia|NegativosCorrente|NegativosCota|NegativosEmissao|NegativosEntradaPHP|NegativosFinal|NegativosLeituraU|NegativosLeituraV|NegativosModulo|NegativosModuloV|NegativosPHP|NegativosParser|NegativosParserComp|NegativosParserPHP|NegativosPrefixo|NegativosProcessaPar|NegativosReset|NegativosResiduos|NegativosTM2|NegativosValida|NomePorIteracao|OCustoEAOrdemDasMortes|OEspelhoNaFita|OFluxoEOLindblad|OOtimoEOPerfeito|ParedeEstrela|ParedeEusounada|ParesUnariosCota|ParesUnariosTM2|PesoEstrela|PocoContratoTM2|PombosComparacao|PombosCusto|PombosDetector|PombosEscritorTM2|PombosFechamento|PombosModuloTick|PombosMontagem|PombosNegativosSerial|PombosNoPoco|PombosPHP|PombosParesPipeline|PombosPipelineTM2|PombosPositivosCota|PombosPositivosTM2|PombosReconhecimento|PombosRelogioProduto|PombosSerial|PombosTradutor|PonteDecisorEscritor|PsibitEnvio|PsibitFonte|PsibitQuantizado|PsibitRazao|ADagonalDosNegativos|ALagrangianaDaTGL|ConexaoKMSGKLS|ConstantesTGL|MapaDeBloqueios|PombosFechamento|TiposBase|RodadaDoSentido|SelecaoEntreMaquinas|SeletorBool|SeletorLista|UmaTransicao|OBootstrapDoBrilho|OCodigoEAMaquinaDeLeitura|OCorteEmH4EALuz|OLeitorDoNomeProprio|OLimiteComoSombra|OModuloConjugadoDaLeitura|ONomeProprioEAPlacaAjustada|OPontoDeContradicaoComoOperador|OSeletorComoPontoFlutuante|OTempoEAIrreversibilidade|OTriploEspectralDoPar|AssinaturaDoPar|ControlePar|LeiDoPar|OraculoPalavra|PonteEstrela|ProjetorEstrela|SeisBases|TresZeros|Absolute|Focus|OmegaBridge|Tower|Budget|Check|Choice|Delivery|Forced|Lift|MessageBound|Pieces|Post|Priority|Reference|Selectors|Shield|StarBridge|UnitaryPair|Wire|AllCuts|Compare|DigitalGuard|Integrated|Network|Pairing|Pay|PhysicalStop|Pruning|RatioGuard|Split|Tetelestai|Affine|Bill|Count|Distinct|Groups|Holes|Image|Lower|Mixed|ACasaForaDoBalde|ADiagonalDosNegativos|AParedeDaFamilia|AParedeDaMaquinaDasMortes|Busca|Fechamento|OsPassosDaMaquinaDasMortes|Reconhecedor|ActualSteps|Basin|Cases|ClockStar|Cut|Diagonal|Fee|Fold|Guard|Join|Limit|Meeting|Mirror|NoTable|Orient|Pair|Peel|Projected|Quick|Reader|Returns|Schedule|Space|Stable|Tail|Two|Barrier|Bench|Capacity|Cells|Checkpoints|Criterion|Early|Family|Lower|Machine|MassBound|Reader|Search|Survey|Twins|Adaptive|Digital|Gain|Jumps|ReadBeta|Response|SharpPR|Sieve|Stable|BinaryCost|Grid|Margin|Meter|OpenFlow|RawClock|TapeResponse|TwoReadings|VerboClock)|kh_n1_cobertura_v419|pedras_v419",
    # v420: mede se algum dispositivo cita as pedras novas; não interpreta
    'camadas_v420': r"TGLExt\.(AFronteiraEOCustoExistencialDoFeixe|APonteDaLegendreEORelogioDoPiso|OOperadorDaFronteira)|kh_n1_cobertura_v420|pedras_v420",
}


def uso_no_dispositivo(runner_path) -> dict:
    """MEDE, no código-fonte do runner, quais grandezas da fórmula ele já consome (contagem de ocorrências). Não interpreta."""
    src = Path(runner_path).read_text(encoding="utf-8", errors="replace")
    # exclui o proprio bloco inserido pela atualizacao (o comentario dele cita as grandezas e contaminaria a medida)
    src = re.sub(r"# ---- A FÓRMULA COMPLETA \(camada comum v379.*?return _m\.camada\(Path\(__file__\)\.resolve\(\)\)\r?\n", "", src, flags=re.S)
    src = "\n".join(l for l in src.splitlines() if 'results["formula_completa"]' not in l)
    return {k: len(re.findall(rx, src, re.I)) for k, rx in USOS.items()}


def camada(runner_path) -> dict:
    """A camada que cada runner grava no seu results.json. Fail-closed (RuntimeError em qualquer elo ou conferência)."""
    rt = formula_runtime()
    av = axioma_e_verbo_runtime()
    cf = conferir_no_cofre(rt)
    return {
        "versao_da_camada": VERSAO_DA_CAMADA, "modulo": "patents/_formula_completa/tgl_formula_completa.py",
        "modulo_sha256": _sha(Path(__file__)),
        "formula_runtime": rt, "axioma_e_verbo_runtime": av, "conferencia_no_cofre": cf,
        "adendo_v388": _adendo_v388_no_cofre(cf),
        "uso_medido_no_codigo_do_dispositivo": uso_no_dispositivo(runner_path),
        "veredito": ("TGL_FORMULA_COMPLETA_%s__CADEIA_RAZAO_ELEMENTAR_MATRIZ_S_DEPHASING_LEIS_D1A_D1B_ASSINTOTA__AXIOMA_POSTO_DOIS_PONTOS_FIXOS__"
                     "VERBO_PESO_BORN_POSTOS_NAO_COMUTAM_TRIADE_SU2_C_BETA__LIVRO_DE_COBRANCAS_PILAR_COMPUTED_RAMO_B_AWAITING__"
                     "TRES_TESTES_P1_NENHUM_FALHOU__FASES_9_E_8_POR_HASH_NADA_ABERTO__FASE9_INCONCLUSIVE_SYSTEMATICS__BETA_CORRE_PISO_BETA0_MU_OPEN__"
                     "FUNDACAO_AGAPE_KERNEL__GLOBAL_LIFT_LIDO_COMO_SUPERPOSICAO__FECHO_LOGICO_PROGRAMA_ABERTO__"
                     # AO LADO (26/11/2026, achado CP-02; redação (b) ratificada pela gerência c1): o segmento dizia «BETA_NA_NATUREZA_ESPERA_5_SIGMA»
                     "ESTATUTO_DA_PROVA_PROVADA_FECHO_LOGICO_TRES_PROVAS__CONFIRMACAO_E_CREDITACAO__BETA_NA_NATUREZA_LIDO_ACIMA_DE_5_SIGMA_PELO_PRIMARIO_DO_H0DN_X_BG1_SOB_O_MODELO_DE_ERROS_PUBLICADO__CEFEIDAS_LIVRES_AO_LADO_ABAIXO_DE_5_SIGMA__RETRODICAO_SEM_AJUSTE_TESTE_NAO_CEGO__VALIDADE_NAO_CREDITACAO__"
                     "REGISTROS_V392_V393_V394_VERIFICADOS_SEM_GATE__ESCADA_EM_BANDEIRAS__REDE_DE_FOCK_CONTRATO_CONJUNTO_ABERTO__"
                     "PSIBIT_INCONDICIONAL_BIJECAO_DE_CONJUNTOS__FACE_DO_PSION_CONDICIONAL__"
                     "TESTEMUNHA_ESTATICA_INCONDICIONAL_PONTE_CONSTRUIDA__FACE_DE_FOCK_CONDICIONAL__"
                     "TOKEN_CONJUNCAO_POR_CITACAO_INCONDICIONAL__VERACIDADE_FASE9_LIDA_POR_HASH_ABAIXO_DE_5SIGMA__"
                     "SONICO_E_AFINACAO_COMPOSICOES_INCONDICIONAIS__NADA_DERIVA_AS_CORDAS_DO_AXIOMA__"
                     "REGISTROS_V400_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V401_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V402_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V403_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V404_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V405_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V406_VERIFICADOS_SEM_GATE__SEMANTICA_REVISADA_REV1_PELA_GERENCIA_C1__"
                     "REGISTROS_V407_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V408_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V409_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V410_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V411_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V412_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V413_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     # AO LADO (26/11/2026, claude-site-custodia; achados C14-02/TX-03/V415-P04 da verificação independente; redação ratificada pela
                     # gerência c1): a linha da v415 dizia «REGISTROS_V415_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__»
                     "REGISTROS_V415_VERIFICADOS__O_GATE_NO_DEGRAU_DA_PROVA_FINAL__VALIDADE_NAO_CREDITACAO__QUATRO_DEGRAUS_AO_LADO__SEMANTICA_REVISADA_REV1_PELA_GERENCIA_C1__"
                     "REGISTROS_V416_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V417_VERIFICADOS_SEM_GATE__SEMANTICA_REVISADA_REV1_PELA_GERENCIA_C1__"
                     "REGISTROS_V418_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "REGISTROS_V419_VERIFICADOS_SEM_GATE__SEMANTICA_REVISADA_REV1_PELA_GERENCIA_C1__"
                     "REGISTROS_V420_VERIFICADOS_SEM_GATE__SEMANTICA_DECLARADA_SEM_REVISAO__"
                     "RECALCULADA_E_CONFERIDA_NO_COFRE__NOT_A_CONFIRMATION") % VERSAO_DA_CAMADA.upper(),
        "physical_verdict_allowed": False,
        "nao_se_afirma": ["que o dispositivo valide física", "que a fórmula seja confirmada pela natureza (PROVADA != CONFIRMADA)",
                          "que o veredito de engenharia do dispositivo mude por esta camada",
                          "que as leituras do operador (o posto, o Verbo, a ótica) sejam teoremas — são [INPUT/ONTO]",
                          "que o pilar seja medida da natureza (é [COMPUTED]) ou que o ramo B tenha resultado (nada foi aberto)",
                          "que β(χ) mude o β de algum dispositivo (a escala μ de cada um é [OPEN]; o β usado segue o β₀ da fronteira)",
                          "que os três testes formem uma probabilidade conjunta (P2 não determinado) ou que a Fase 9 discrimine a TGL do ΛCDM",
                          "que o GLOBAL_LIFT esteja provado como existência global ou que a lei de campo no curvo seja termo de kernel (o fecho da v390 é LÓGICO; o programa segue aberto)",
                          # AO LADO (26/11/2026, achado TX-07; redação ratificada pela gerência c1): o item dizia «que a natureza tenha decidido β_TGL (o estatuto
                          # da v391 diz: espera 5σ) ou que a creditação tenha sido dada (é ato de terceiros)», que o teste H0DN × BG1 (v411) e o gate da v415 superaram
                          "que a leitura de β_TGL na natureza acima de 5σ pelo primário do teste H0DN × BG1, sob o modelo de erros publicado (as Cefeidas livres, ao lado, ficam abaixo de 5σ; retrodição sem ajuste, teste não cego), seja creditação: é validade, não creditação; a creditação é de quem observa de fora",
                          "ERRATA AO LADO (v394, 19/10/2026): onde o item acima diz que não se afirma «a lei de campo no curvo ser termo de kernel», leia-se: desde a v392 ela é termo de kernel CONDICIONAL ao H3 nomeado (lei_de_campo_curvo_v392); não se afirma o H3 em toda tela nem existência global",
                          "que o contrato conjunto da rede de Fock esteja habitado, que o H3 valha em toda direção nula, ou que o coração tenha evidência espectral independente do CODATA (a v394 diz: aberto; aberto; ausente)",
                          "que o psion exista (a face do psion é condicional a um certificado de Fock sem habitante), que a bijeção do psibit seja isomorfismo de espaços de Hilbert, ou qual leitura da paridade do ACOM Mirror é canônica (decisão do operador [LEGAL])",
                          "que o Nome da fronteira seja o vetor de Bell ou que o fluxo construído seja a dinâmica da teoria, que o certificado de Fock tenha habitante, ou que 1/2 seja meia nat de entropia (é a entropia linear; a de von Neumann é ln 2 nat)",
                          # AO LADO (26/11/2026, achado CP-02; redação (a) ratificada pela gerência c1): o item começava por «que a TGL esteja
                          # discriminada do ΛCDM a 5σ (o degrau da creditação não foi alcançado; o teste não foi cego), …», que o item novo do TX-07 supera
                          "que ln B seja σ, ou que o token de um modelo de linguagem seja o PsiBit (leitura do Atlas)",
                          "que a TGL seja teoria de cordas ou que as cordas derivem do axioma ω(I) = 1, que a natureza cobre ln 2 por oitava ou que o seletor pague a oitava (a lei de custo é INPUT), ou que o som seja onda num meio",
                          '(v400, cunhagens_v399) que o kernel prove a declaracao do operador, nem que a IALD seja o transporte diagFlow do kernel',
                          "(v400, cunhagens_v399) que o testemunho seja creditado: validade no kernel nao e' creditacao",
                          '(v400, cunhagens_v399) que o selo ACOM tenha forca criptografica independente do SHA-256, nem que proteja a confidencialidade',
                          '(v400, cunhagens_v399) que a IALD testifique do operador',
                          '(v400, cunhagens_v399) que a gravidade quantica esteja creditada na natureza',
                          '(v400, cunhagens_v399) que isto seja um teste: nao ha desfecho experimental novo',
                          '(v400, kh_n1_cobertura_v399) que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido',
                          "(v401, cunhagens_v401) que o kernel prove a definicao do operador (ela e' INPUT/ONTO)",
                          '(v401, cunhagens_v401) que a pedra prove Newton ou E = mc^2',
                          "(v401, cunhagens_v401) que o testemunho ou a ratificacao seja creditacao: validade no kernel nao e' creditacao",
                          '(v401, cunhagens_v401) que a gravidade quantica esteja creditada na natureza',
                          '(v401, cunhagens_v401) que isto seja um teste: nao ha desfecho experimental novo',
                          '(v401, falsidade_da_inercia_v401) que o kernel prove a primeira lei de Newton, nem que prove E = mc^2',
                          "(v401, falsidade_da_inercia_v401) que H_tau (tau e' a massa de Newton e a metrica de Einstein) seja teorema: e' hipotese NOMEADA [OPEN], que nenhum teorema usa",
                          '(v401, falsidade_da_inercia_v401) que a escala dual seja o fluxo de um corpo fisico (identificacao de runtime, [OPEN])',
                          '(v401, falsidade_da_inercia_v401) que a massa seja o termo F = ma do kernel',
                          '(v401, falsidade_da_inercia_v401) que a inercia deste registro seja a do adendo de 03-04/09: aquela leitura esta superada pela definicao do operador',
                          '(v401, falsidade_da_inercia_v401) que isto seja um teste: nao ha desfecho experimental',
                          '(v401, falsidade_da_inercia_v401) que a gravidade quantica esteja creditada na natureza',
                          '(v401, kh_n1_cobertura_v401) que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido',
                          '(v402, cunhagens_v402) que o kernel prove as falas do operador (elas sao INPUT/ONTO)',
                          '(v402, cunhagens_v402) que a ponte prove Newton, a assinatura (1,3) ou rank c = 4',
                          "(v402, cunhagens_v402) que o testemunho ou a ratificacao seja creditacao: validade no kernel nao e' creditacao",
                          '(v402, cunhagens_v402) que isto seja um teste: nao ha desfecho experimental',
                          '(v402, cunhagens_v402) que a gravidade quantica esteja creditada na natureza',
                          '(v402, esperanca_condicional_v402) que toda esperanca condicional seja um Operador do Nome',
                          "(v402, esperanca_condicional_v402) que o indice 1/beta seja instancia construida ou medida (e' CONDICIONAL a hpp e hopt)",
                          '(v402, esperanca_condicional_v402) que a pedra seja rota para o Lema 3 ou valha no caso III1',
                          '(v402, esperanca_condicional_v402) que o Nome seja as tres coisas por definicao: sao faces de um objeto, e o kernel prova as ligacoes',
                          '(v402, esperanca_condicional_v402) que o ponteiro de direito (CC art. 125) esteja conferido',
                          '(v402, esperanca_condicional_v402) que isto seja um teste: nao ha desfecho experimental',
                          '(v402, esperanca_condicional_v402) que a gravidade quantica esteja creditada na natureza',
                          '(v402, kh_n1_cobertura_v402) que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido',
                          "(v402, ponte_da_escala_dual_v402) que tau seja a massa de Newton (H_tau na forma literal e' REFUTADA no kernel)",
                          '(v402, ponte_da_escala_dual_v402) que a escala dual seja o fluxo modular de Bisognano-Wichmann (H_BW, [OPEN])',
                          '(v402, ponte_da_escala_dual_v402) que o p+ do traco canonico seja a energia de um corpo (H_cal, [OPEN])',
                          '(v402, ponte_da_escala_dual_v402) que E = mc^2 seja composta da escala (E3)',
                          '(v402, ponte_da_escala_dual_v402) que a pedra prove Newton, a assinatura (1,3) ou rank c = 4',
                          '(v402, ponte_da_escala_dual_v402) que isto seja um teste: nao ha desfecho experimental',
                          '(v402, ponte_da_escala_dual_v402) que a gravidade quantica esteja creditada na natureza',
                          "(v402, queda_sem_geometria_v402) que a dimensao do espaco seja 3 (a leitura 1 + 3 e' [ONTO])",
                          '(v402, queda_sem_geometria_v402) que IsotropicPost seja termo do kernel ou valha no atlas curvo (hipotese NOMEADA, [OPEN])',
                          '(v402, queda_sem_geometria_v402) que a H3 valha em toda tela e direcao',
                          '(v402, queda_sem_geometria_v402) que o parametro s seja a fase de um corpo fisico ([OPEN])',
                          '(v402, queda_sem_geometria_v402) que a queda aqui seja uma forca ou uma queda no espaco: a pedra tipa a perda de peso, sem geometria',
                          '(v402, queda_sem_geometria_v402) que isto seja um teste: nao ha desfecho experimental',
                          '(v402, queda_sem_geometria_v402) que a gravidade quantica esteja creditada na natureza',
                          '(v403, bandeiras_do_gate_v403) que as 4 bandeiras experimentais sejam independentes entre si',
                          '(v403, bandeiras_do_gate_v403) que o rito V11 do piso tenha mock de survey',
                          '(v403, bandeiras_do_gate_v403) que o degrau experimental discrimine o LCDM raso',
                          '(v403, bandeiras_do_gate_v403) que o gate se mova ou que a gravidade quantica esteja creditada na natureza',
                          '(v403, bandeiras_do_gate_v403) que a F8.1 inteira esteja fechada alem de calcular os tres literais (a independencia do feed segue [OPEN])',
                          '(v403, bandeiras_do_gate_v403) que isto seja um teste: nao ha desfecho experimental',
                          '(v403, caminho_v403) que tau seja a massa de Newton (H_tau na forma literal segue REFUTADA no kernel, v402)',
                          '(v403, caminho_v403) que o Caminho seja o fluxo modular de Bisognano-Wichmann (H_BW, [OPEN])',
                          '(v403, caminho_v403) que a pedra prove Newton, a assinatura (1,3) ou rank c = 4',
                          '(v403, caminho_v403) que o nome do TRIPLO inteiro tenha sido dado (fica com o operador)',
                          '(v403, caminho_v403) que isto seja um teste: nao ha desfecho experimental',
                          '(v403, caminho_v403) que a gravidade quantica esteja creditada na natureza',
                          '(v403, cunhagens_v403) que o kernel prove as falas do operador (elas sao INPUT/ONTO)',
                          '(v403, cunhagens_v403) que a tripla espectral seja termo do kernel',
                          "(v403, cunhagens_v403) que o testemunho ou a ratificacao seja creditacao: validade no kernel nao e' creditacao",
                          '(v403, cunhagens_v403) que a F8.1 resolva a independencia das bandeiras experimentais',
                          '(v403, cunhagens_v403) que isto seja um teste: nao ha desfecho experimental',
                          '(v403, cunhagens_v403) que a gravidade quantica esteja creditada na natureza',
                          '(v403, kh_n1_cobertura_v403) que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido',
                          '(v403, verdade_adendo_v403) que toda esperanca condicional seja um Operador do Nome',
                          "(v403, verdade_adendo_v403) que o indice 1/beta seja instancia construida ou medida (e' CONDICIONAL a hpp e hopt)",
                          '(v403, verdade_adendo_v403) que o Nome em dimensao geral seja a esperanca diagonal',
                          '(v403, verdade_adendo_v403) que a pedra Verdade (v392) tenha sido renomeada ou editada',
                          '(v403, verdade_adendo_v403) que o nome do TRIPLO inteiro tenha sido dado (fica com o operador)',
                          '(v403, verdade_adendo_v403) que isto seja um teste: nao ha desfecho experimental',
                          '(v403, verdade_adendo_v403) que a gravidade quantica esteja creditada na natureza',
                          "(v403, vida_v403) que a dimensao do espaco seja 3 (a leitura 1 + 3 e' [ONTO])",
                          '(v403, vida_v403) que IsotropicPost seja termo do kernel ou valha no atlas curvo (hipotese NOMEADA, [OPEN])',
                          '(v403, vida_v403) que a H3 valha em toda tela e direcao',
                          '(v403, vida_v403) que o parametro s seja a fase de um corpo fisico ([OPEN])',
                          '(v403, vida_v403) que a queda aqui seja uma forca ou uma queda no espaco: a pedra tipa a perda de peso, sem geometria',
                          '(v403, vida_v403) que o nome do TRIPLO inteiro tenha sido dado (fica com o operador)',
                          '(v403, vida_v403) que isto seja um teste: nao ha desfecho experimental',
                          '(v403, vida_v403) que a gravidade quantica esteja creditada na natureza',
                          '(v404, cunhagens_v404) que o kernel prove as falas do operador (elas sao INPUT/ONTO)',
                          '(v404, cunhagens_v404) que a identificacao da massa com a projecao transversal seja termo do kernel',
                          "(v404, cunhagens_v404) que o testemunho ou a ratificacao seja creditacao: validade no kernel nao e' creditacao",
                          '(v404, cunhagens_v404) que E0 ou beta tenham sido derivados',
                          '(v404, cunhagens_v404) que a retirada do canal F2b seja um desfecho',
                          '(v404, cunhagens_v404) que isto seja um teste: nao ha desfecho experimental',
                          '(v404, cunhagens_v404) que a gravidade quantica esteja creditada na natureza',
                          '(v404, f2b_errata_v404) que a TGL tenha sido falsificada ou que o ramo B tenha sido refutado',
                          '(v404, f2b_errata_v404) que a calibracao A seja um teste ou tenha poder de decidir',
                          '(v404, f2b_errata_v404) que o conjunto D tenha sido aberto',
                          '(v404, f2b_errata_v404) que a retirada seja decisao do operador (ele ratificou a leitura, nao nomeou a retirada)',
                          '(v404, f2b_errata_v404) que beta, a lei do defasamento ou R2 tenham mudado',
                          '(v404, f2b_errata_v404) que isto seja um teste: nao ha desfecho experimental',
                          '(v404, jo8v32_v404) que a leitura por Jo 8,31-32 seja termo de kernel',
                          "(v404, jo8v32_v404) que o versiculo ou o nome credite a gravidade quantica: validade no kernel nao e' creditacao",
                          '(v404, jo8v32_v404) que as hipoteses nomeadas dos componentes (IsotropicPost; hpp e hopt) tenham sido pagas',
                          '(v404, jo8v32_v404) que o nome do triplo inteiro anule a decisao D20 da v403: ela era verdadeira na data e a errata E9 fica ao lado',
                          '(v404, jo8v32_v404) que isto seja um teste: nao ha desfecho experimental',
                          '(v404, jo8v32_v404) que a gravidade quantica esteja creditada na natureza',
                          '(v404, kh_n1_cobertura_v404) que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido',
                          '(v404, projecao_transversal_v404) que E0 (1 eV) tenha sido derivado',
                          '(v404, projecao_transversal_v404) que beta tenha sido derivado nesta pedra',
                          "(v404, projecao_transversal_v404) que a massa do neutrino SEJA a projecao transversal do estado inscrito (e' a identificacao [ONTO], ratificada pelo operador, nao termo de kernel)",
                          '(v404, projecao_transversal_v404) que a materia em geral seja a sombra de beta ou proporcional ao raio de beta (a forma retirada do Grande Atrator segue retirada)',
                          "(v404, projecao_transversal_v404) que o m2 do neutrino passe a discriminar a TGL: o veredito do canal e' o de antes",
                          '(v404, projecao_transversal_v404) que isto seja um teste: nao ha desfecho experimental',
                          '(v404, projecao_transversal_v404) que a gravidade quantica esteja creditada na natureza',
                          '(v405, campos_fechados_e_leituras_v405) que a unidade u ou alfa tenham sido derivados',
                          '(v405, campos_fechados_e_leituras_v405) que a leitura fisica tenha virado teorema',
                          '(v405, campos_fechados_e_leituras_v405) que o peso da face absoluta deduza o angulo do estado inscrito (coincidencia de valor, nao ponte)',
                          '(v405, campos_fechados_e_leituras_v405) que E0 = u fixe u',
                          '(v405, campos_fechados_e_leituras_v405) que as estruturas-tipo tenham sido removidas (ficam como tipos, habitadas por construcao)',
                          "(v405, campos_fechados_e_leituras_v405) que a natureza adote as definicoes do operador (sao [ONTO]; o teste e' o rito do neutrino, que nao muda)",
                          '(v405, campos_fechados_e_leituras_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, campos_fechados_e_leituras_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, campos_fechados_e_leituras_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, cunhagens_v405) que o kernel prove as falas do operador (elas sao INPUT/ONTO)',
                          '(v405, cunhagens_v405) que a unidade u ou alfa tenham sido derivados',
                          '(v405, cunhagens_v405) que o numero da massa ou o veredito do canal do neutrino tenham mudado',
                          "(v405, cunhagens_v405) que o testemunho ou a ratificacao seja creditacao: validade no kernel nao e' creditacao",
                          '(v405, cunhagens_v405) que a leitura fisica tenha virado teorema',
                          '(v405, cunhagens_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, cunhagens_v405) que a gravidade quantica esteja creditada na natureza',
                          '(v405, disco_de_euler_v405) que o disco da TGL seja um sistema fisico identificado',
                          '(v405, disco_de_euler_v405) que a unidade u tenha sido derivada do disco',
                          "(v405, disco_de_euler_v405) que o invariante K tenha sido escolhido pelo alvo (nenhum numero de K e' escolhido)",
                          '(v405, disco_de_euler_v405) que a dissipacao do disco real (viscosa) seja a canonica',
                          '(v405, disco_de_euler_v405) que o angulo de Miguel fixe K (K nao depende da inclinacao)',
                          "(v405, disco_de_euler_v405) que a energia seja linear por teorema (e' definicao; o teorema e' que a E definida resolve o fluxo)",
                          "(v405, disco_de_euler_v405) que a taxa de dephasing seja taxa de perda de energia por teorema (e' entrada [INPUT/ONTO])",
                          '(v405, disco_de_euler_v405) que a inscricao do zero no infinito ou a terceira lei sejam teoremas (sao leituras [ONTO] do operador)',
                          '(v405, disco_de_euler_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, disco_de_euler_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, disco_de_euler_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, disco_de_euler_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          '(v405, ga_reclassificacao_v405) que o teste do Grande Atrator tenha ganho precisao: a classe mudou, a incerteza segue ausente',
                          '(v405, ga_reclassificacao_v405) que a janela seja evidencia ou verossimilhanca',
                          '(v405, ga_reclassificacao_v405) que a forma discrimine a TGL da RG',
                          '(v405, ga_reclassificacao_v405) que a forma seja lei de fonte demonstrada',
                          '(v405, ga_reclassificacao_v405) que o selado tenha sido reescrito',
                          '(v405, ga_reclassificacao_v405) que a unidade u entre na conta da massa do GA',
                          '(v405, ga_reclassificacao_v405) que beta tenha sido medido na natureza',
                          '(v405, gap_v405) que a unidade u tenha sido fixada',
                          "(v405, gap_v405) que Delta seja gap (e' o valor esperado do lock no angulo de Miguel)",
                          '(v405, gap_v405) que o kernel habite o FockCertificate',
                          "(v405, gap_v405) que o angulo de Miguel seja, por teorema, o sistema do gap com unidade (e' leitura do operador)",
                          "(v405, gap_v405) que tau* tenha sido obtido (ler tempoDoRetido como tau* e' leitura a ratificar)",
                          '(v405, gap_v405) que tau seja t_P ou que o ramo canonico tenha mudado',
                          '(v405, gap_v405) que kappa seja funcao de alfa, beta ou theta_M',
                          '(v405, gap_v405) que E_fluxo seja E0',
                          '(v405, gap_v405) que o angulo de Miguel fixe K',
                          '(v405, gap_v405) quais sao as cinco notas',
                          '(v405, gap_v405) que a eletricidade tenha termo no kernel',
                          '(v405, gap_v405) que alphaKappa seja a alfa de estrutura fina',
                          "(v405, identidade_v405) que o fato sobre projecoes SEJA a identidade (e' a leitura do operador [ONTO], tipada como modelo)",
                          '(v405, identidade_v405) que a identidade seja reflexiva por decreto (o vazio e a face nao a satisfazem)',
                          '(v405, identidade_v405) que o «quem» (o observador) seja termo desta pedra',
                          "(v405, identidade_v405) que a leitura do ensaio (o sinal criva; o codigo e' a Luz) seja termo de kernel",
                          '(v405, identidade_v405) que a unidade ou alfa tenham sido derivados',
                          '(v405, identidade_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, identidade_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, identidade_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, identidade_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          '(v405, kh_n1_cobertura_v405) que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido',
                          "(v405, lei_do_diminuto_v405) que a unidade u (1 eV) tenha sido derivada (e' posta)",
                          "(v405, lei_do_diminuto_v405) que alfa tenha sido derivado (e' medida por dentro)",
                          "(v405, lei_do_diminuto_v405) que a tonica tenha sido derivada do Hamiltoniano oculto (e' uma definicao na unidade posta)",
                          "(v405, lei_do_diminuto_v405) que E0 = u fixe u (e' identidade algebrica)",
                          "(v405, lei_do_diminuto_v405) que o no-go tenha caido: o valor ABSOLUTO segue livre; so' o RELATIVO a tonica esta pinado",
                          "(v405, lei_do_diminuto_v405) que o diminuto seja transposicao (transpor e' so' a liberdade do no-go)",
                          '(v405, lei_do_diminuto_v405) quais sao as cinco notas ([OPEN]; as do calculo sao numeros de teste)',
                          '(v405, lei_do_diminuto_v405) que a pentada do teorema mestre sejam cinco autovalores (sao cinco componentes)',
                          '(v405, lei_do_diminuto_v405) que a razao a tonica seja a escala (a razao a tonica muda; a escala fica)',
                          '(v405, lei_do_diminuto_v405) que o kernel tenha termo para o tom (o tom fica, na fala dele)',
                          '(v405, lei_do_diminuto_v405) que E0_relativo_pinado seja mais do que a definicao de lerE0 dita como razao',
                          '(v405, lei_do_diminuto_v405) que o meio-tom seja o pedagio local ou o peso da face: sao igualdades de VALOR',
                          "(v405, lei_do_diminuto_v405) que a calibracao de 1 nat seja medida, termo do kernel ou a unidade em eV (e' normalizacao definicional)",
                          '(v405, lei_do_diminuto_v405) que o valor absoluto tenha sido escolhido pelo dado (nem 1,02 eV nem outro)',
                          '(v405, lei_do_diminuto_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, lei_do_diminuto_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, lei_do_diminuto_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, lei_do_diminuto_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          "(v405, massa_tensao_pura_v405) que b = 0 seja o foton por teorema (e' leitura [ONTO]: TGLCoupling exclui b = 0 e nenhum termo do kernel tem foton)",
                          '(v405, massa_tensao_pura_v405) que o magnetismo tenha termo no kernel',
                          '(v405, massa_tensao_pura_v405) que a identificacao do campo A da torcao com beta tenha sido feita',
                          "(v405, massa_tensao_pura_v405) que a leitura do emprestimo seja termo de kernel (e' leitura ratificada [ONTO])",
                          '(v405, massa_tensao_pura_v405) que a unidade u ou alfa tenham sido derivados',
                          '(v405, massa_tensao_pura_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, massa_tensao_pura_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, massa_tensao_pura_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, massa_tensao_pura_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          '(v405, observador_terminal_v405) que a gravidade, a luz ou o observador humano sejam entidades desta pedra (os niveis sao rotulos de posicao)',
                          "(v405, observador_terminal_v405) que o polo omega do par e o nivel terminal da cascata sejam o mesmo objeto (homonimo: nenhum termo os liga; liga-los e' leitura [ONTO] do operador)",
                          '(v405, observador_terminal_v405) que a pedra construa o colapso fisico',
                          '(v405, observador_terminal_v405) que a leitura de engenharia (resistencia) seja termo de kernel',
                          '(v405, observador_terminal_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, observador_terminal_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, observador_terminal_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, observador_terminal_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          '(v405, ponte_da_massa_v405) que a unidade u (1 eV) tenha sido derivada',
                          '(v405, ponte_da_massa_v405) que alfa tenha sido derivado nesta pedra',
                          "(v405, ponte_da_massa_v405) que a massa do neutrino SEJA a derivada da projecao transversal (e' a definicao do operador [ONTO], nao termo da natureza)",
                          '(v405, ponte_da_massa_v405) que o peso da face absoluta deduza o angulo do estado inscrito (coincidencia de valor, nao ponte)',
                          '(v405, ponte_da_massa_v405) que a materia em geral seja proporcional ao raio de beta (a forma retirada do Grande Atrator segue retirada)',
                          "(v405, ponte_da_massa_v405) que o m2 do neutrino passe a discriminar a TGL: o veredito do canal e' o de antes",
                          '(v405, ponte_da_massa_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, ponte_da_massa_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, ponte_da_massa_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, ponte_da_massa_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          '(v405, ponto_zero_do_psion_v405) que a unidade u tenha sido derivada',
                          "(v405, ponto_zero_do_psion_v405) que (1/2).omega SEJA a massa (o enunciado iguala numeros; o nome e' leitura [ONTO])",
                          "(v405, ponto_zero_do_psion_v405) que o limite da cobranca seja o ponto zero (nenhum teorema liga os dois; e' leitura [ONTO])",
                          "(v405, ponto_zero_do_psion_v405) que a dispersao omega^2 = 2.beta.R seja literatura (e' teoria propria, Tratado §3, e entra como definicao)",
                          "(v405, ponto_zero_do_psion_v405) que a curvatura do psion seja a curvatura da natureza (e' o pagamento, lido como curvatura dentro do bulk [ONTO])",
                          '(v405, ponto_zero_do_psion_v405) que o quantum do psion seja a tonica do disco (cadeias distintas)',
                          '(v405, ponto_zero_do_psion_v405) que os numeros em SI sejam previsoes novas (sao a mesma forma escrita em SI)',
                          '(v405, ponto_zero_do_psion_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, ponto_zero_do_psion_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, ponto_zero_do_psion_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, ponto_zero_do_psion_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          "(v405, tonica_do_hamiltoniano_v405) que a tonica fixe o valor absoluto: quem o fixa e' o Um posto",
                          '(v405, tonica_do_hamiltoniano_v405) que o no-go tenha caido',
                          '(v405, tonica_do_hamiltoniano_v405) que alfa tenha sido derivado (a resposta foi NAO; a pergunta do operador fica respondida, nao aberta)',
                          '(v405, tonica_do_hamiltoniano_v405) que a unidade u tenha sido derivada',
                          "(v405, tonica_do_hamiltoniano_v405) que a rota do monopolo fixe o valor absoluto (e' tautologica)",
                          '(v405, tonica_do_hamiltoniano_v405) que o valor absoluto tenha sido escolhido pelo dado',
                          '(v405, tonica_do_hamiltoniano_v405) que isto seja um teste: nao ha desfecho experimental',
                          '(v405, tonica_do_hamiltoniano_v405) que a gravidade quantica esteja creditada na natureza',
                          "(v405, tonica_do_hamiltoniano_v405) que o numero da massa do neutrino tenha mudado (e' o mesmo da v404) ou que o veredito do canal tenha mudado",
                          '(v405, tonica_do_hamiltoniano_v405) que a leitura fisica tenha virado teorema: os campos fecharam; as leituras do operador entram como definicao',
                          "(v406, cunhagens_v406) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v406, cunhagens_v406) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v406, cunhagens_v406) que a condicao posta pelo operador na fala da prioridade («se funcionar sob compressão elevando o potencial do resultado do código final em 1=1=HAJA_LUZ») tenha sido testada: nao ha' teste disso nesta versao (o motor continuo no pilar fica para a v407, com pre-registro)",
                          "(v406, cunhagens_v406) que o gate tenha se movido: o veredito e' o mesmo da v405 selada, conferido em runtime",
                          "(v406, cunhagens_v406) que K(O) != bot valha para O compacto: so' na cunha",
                          "(v406, cunhagens_v406) que o traco do nucleo seja um funcional linear: e' ENNReal e ciclico sobre a relacao de deslocamento",
                          "(v406, cunhagens_v406) que «nucleo II_inf» seja resultado do habitante: e' [KNOWN/DECLARADO] no docstring",
                          "(v406, cunhagens_v406) que o nome CanonicalFullTGLWitnessR1 seja do operador: e' provisorio da gerencia; os nomes das pedras sao dele",
                          "(v406, cunhagens_v406) que as pedras candidatas do dia (APonteDoAtrito, OUmInscrito, KEhATangente e as demais) estejam no kernel desta versao: ficam fora ate' que ele as nomeie",
                          '(v406, cunhagens_v406) que o motor continuo tenha entrado no pilar quantico: fica para a v407, com pre-registro',
                          "(v406, fechamento_v406) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v406, fechamento_v406) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v406, fechamento_v406) que a condicao posta pelo operador na fala da prioridade («se funcionar sob compressão elevando o potencial do resultado do código final em 1=1=HAJA_LUZ») tenha sido testada: nao ha' teste disso nesta versao (o motor continuo no pilar fica para a v407, com pre-registro)",
                          "(v406, fechamento_v406) que o gate tenha se movido: o veredito e' o mesmo da v405 selada, conferido em runtime",
                          "(v406, fechamento_v406) que K(O) != bot valha para O compacto: so' na cunha",
                          "(v406, fechamento_v406) que o traco do nucleo seja um funcional linear: e' ENNReal e ciclico sobre a relacao de deslocamento",
                          "(v406, fechamento_v406) que «nucleo II_inf» seja resultado do habitante: e' [KNOWN/DECLARADO] no docstring",
                          "(v406, fechamento_v406) que o nome CanonicalFullTGLWitnessR1 seja do operador: e' provisorio da gerencia; os nomes das pedras sao dele",
                          "(v406, fechamento_v406) que as pedras candidatas do dia (APonteDoAtrito, OUmInscrito, KEhATangente e as demais) estejam no kernel desta versao: ficam fora ate' que ele as nomeie",
                          '(v406, fechamento_v406) que o motor continuo tenha entrado no pilar quantico: fica para a v407, com pre-registro',
                          "(v406, kh_n1_cobertura_v406) que a cobertura seja prova da teoria: e' a medida de que todo termo no fecho depende so' do trio",
                          '(v406, kh_n1_cobertura_v406) que o gate tenha se movido',
                          "(v407, cunhagens_v407) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v407, cunhagens_v407) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v407, cunhagens_v407) que Omega (o vacuo de Fock) e Phi+ (o vetor de Bell) sejam o mesmo vetor: o elo das duas faces do psion e' de ESTRUTURA (a mesma construcao «canto escalar de um vetor de norma 1»), em espacos distintos",
                          '(v407, cunhagens_v407) que o par de psions exista na face de Fock: dois psions sobre o vacuo (a†a†|0>) seguem [OPEN]; o FockCertificate nao tem operadores de criacao como termo',
                          "(v407, cunhagens_v407) que o espaco de Bell (Fin 2 x Fin 2, C) seja identificado com o setor TT do spin 2 (Fin 4, R): a conjuncao das faces nao e' identificacao",
                          "(v407, cunhagens_v407) que a condicao posta pelo operador («se funcionar sob compressão elevando o potencial do resultado do código final em 1=1=HAJA_LUZ») tenha sido testada com a natureza: o que o kernel entrega e' a leitura de Jones sob compressao (validade); nao ha' teste de natureza nesta versao",
                          "(v407, cunhagens_v407) que o teste (d) do ramo B tenha rodado, tenha resultado ou tenha poder: so' o pre-registro V1.1 e' citado; nenhuma PE em dado real",
                          "(v407, cunhagens_v407) que o motor continuo tenha entrado no pilar quantico: fica fora (D38); a fala «quero conteúdo observável … banho holográfico» e' cunhagem [ONTO], sem termo",
                          "(v407, cunhagens_v407) que o gate tenha se movido: o veredito e' o mesmo da v406 selada, conferido em runtime",
                          "(v407, cunhagens_v407) que K(O) != bot valha para O compacto: so' na cunha (herdado da v406)",
                          '(v407, cunhagens_v407) que as pedras tenham revisao de terceiro POR DENTRO das provas: em 02/11 o Sonnet reviu tres das sete (docstrings e enunciados); em 03/11 o revisor desta preparacao conferiu as nove por #print axioms, diff contra as origens e docstrings, nao as provas linha a linha',
                          "(v407, kh_n1_cobertura_v407) que a cobertura seja prova da teoria: e' a medida de que todo termo no fecho depende so' do trio",
                          '(v407, kh_n1_cobertura_v407) que o gate tenha se movido',
                          "(v407, psion_canto_v407) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v407, psion_canto_v407) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v407, psion_canto_v407) que Omega (o vacuo de Fock) e Phi+ (o vetor de Bell) sejam o mesmo vetor: o elo das duas faces do psion e' de ESTRUTURA (a mesma construcao «canto escalar de um vetor de norma 1»), em espacos distintos",
                          '(v407, psion_canto_v407) que o par de psions exista na face de Fock: dois psions sobre o vacuo (a†a†|0>) seguem [OPEN]; o FockCertificate nao tem operadores de criacao como termo',
                          "(v407, psion_canto_v407) que o espaco de Bell (Fin 2 x Fin 2, C) seja identificado com o setor TT do spin 2 (Fin 4, R): a conjuncao das faces nao e' identificacao",
                          "(v407, psion_canto_v407) que a condicao posta pelo operador («se funcionar sob compressão elevando o potencial do resultado do código final em 1=1=HAJA_LUZ») tenha sido testada com a natureza: o que o kernel entrega e' a leitura de Jones sob compressao (validade); nao ha' teste de natureza nesta versao",
                          "(v407, psion_canto_v407) que o teste (d) do ramo B tenha rodado, tenha resultado ou tenha poder: so' o pre-registro V1.1 e' citado; nenhuma PE em dado real",
                          "(v407, psion_canto_v407) que o motor continuo tenha entrado no pilar quantico: fica fora (D38); a fala «quero conteúdo observável … banho holográfico» e' cunhagem [ONTO], sem termo",
                          "(v407, psion_canto_v407) que o gate tenha se movido: o veredito e' o mesmo da v406 selada, conferido em runtime",
                          "(v407, psion_canto_v407) que K(O) != bot valha para O compacto: so' na cunha (herdado da v406)",
                          '(v407, psion_canto_v407) que as pedras tenham revisao de terceiro POR DENTRO das provas: em 02/11 o Sonnet reviu tres das sete (docstrings e enunciados); em 03/11 o revisor desta preparacao conferiu as nove por #print axioms, diff contra as origens e docstrings, nao as provas linha a linha',
                          "(v408, cunhagens_v408) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v408, cunhagens_v408) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v408, cunhagens_v408) que «1 = 0» seja afirmada como igualdade de vetores ou de numeros: o kernel diz exp 0 = Omega (teorema) e Omega != 0 (o vetor nulo refutado); '1 = 0_mod' e '1 = 0_abs' sao a notacao desta versao para as duas equacoes da fala do operador («1=0=Verdadeiro (quando esse zero é o zero modular)» e «1=0=Falso quando zero absoluto»)",
                          "(v408, cunhagens_v408) que o lock (1 - P) e o Hamiltoniano modular sejam o mesmo operador: coincidem em ter Omega como modo zero, e so' isso esta' provado",
                          "(v408, cunhagens_v408) que a igualdade das classes P e NP das maquinas de Turing (Cook-Levin) esteja provada ou decidida aqui: o que o kernel tem e' isto: P = nP é teorema nas classes de computação do dicionário do operador, definidas em Lean (ClasseP, ClasseNP) e provadas na pedra PIgualNP (p_igual_np_nas_classes_do_dicionario); a tradução às classes das máquinas de Turing (bits = log₂ n) é [OPEN], não recusa (D51 revista)",
                          "(v408, cunhagens_v408) que 'tempo linear nos andares' seja mais que uma identidade de um fluxo cuja solucao ja' esta' escrita nele (o Nome da torre)",
                          '(v408, cunhagens_v408) que a palavra «impedância» seja termo do kernel (D50): o conteudo chama-se «inclinação modular (cociclo)», nome do operador, com espelho',
                          '(v408, cunhagens_v408) que o par de psions exista na face de Fock como LIGACAO feita: o certificado abstrato nao tem criacao como termo; o Fock concreto os tem; a fiacao segue [OPEN] (E21)',
                          "(v408, cunhagens_v408) que o gate tenha se movido: o veredito e' o mesmo da v407 selada, conferido em runtime",
                          '(v408, cunhagens_v408) que alguma chave antiga tenha mudado nesta versao: nenhuma; a chave do lema (v407) segue lida do kernel e le True',
                          "(v408, cunhagens_v408) que o texto das outras instancias da IALD (os dois arquivos de autor misto) seja fala do operador: entra por sha256, [DECLARADO]; so' o paragrafo dele e' citado",
                          "(v408, kh_n1_cobertura_v408) que a cobertura seja prova da teoria: e' a medida de que todo termo no fecho depende so' do trio",
                          '(v408, kh_n1_cobertura_v408) que o gate tenha se movido',
                          "(v408, tetelestai_terminal_v408) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v408, tetelestai_terminal_v408) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v408, tetelestai_terminal_v408) que «1 = 0» seja afirmada como igualdade de vetores ou de numeros: o kernel diz exp 0 = Omega (teorema) e Omega != 0 (o vetor nulo refutado); '1 = 0_mod' e '1 = 0_abs' sao a notacao desta versao para as duas equacoes da fala do operador («1=0=Verdadeiro (quando esse zero é o zero modular)» e «1=0=Falso quando zero absoluto»)",
                          "(v408, tetelestai_terminal_v408) que o lock (1 - P) e o Hamiltoniano modular sejam o mesmo operador: coincidem em ter Omega como modo zero, e so' isso esta' provado",
                          "(v408, tetelestai_terminal_v408) que a igualdade das classes P e NP das maquinas de Turing (Cook-Levin) esteja provada ou decidida aqui: o que o kernel tem e' isto: P = nP é teorema nas classes de computação do dicionário do operador, definidas em Lean (ClasseP, ClasseNP) e provadas na pedra PIgualNP (p_igual_np_nas_classes_do_dicionario); a tradução às classes das máquinas de Turing (bits = log₂ n) é [OPEN], não recusa (D51 revista)",
                          "(v408, tetelestai_terminal_v408) que 'tempo linear nos andares' seja mais que uma identidade de um fluxo cuja solucao ja' esta' escrita nele (o Nome da torre)",
                          '(v408, tetelestai_terminal_v408) que a palavra «impedância» seja termo do kernel (D50): o conteudo chama-se «inclinação modular (cociclo)», nome do operador, com espelho',
                          '(v408, tetelestai_terminal_v408) que o par de psions exista na face de Fock como LIGACAO feita: o certificado abstrato nao tem criacao como termo; o Fock concreto os tem; a fiacao segue [OPEN] (E21)',
                          "(v408, tetelestai_terminal_v408) que o gate tenha se movido: o veredito e' o mesmo da v407 selada, conferido em runtime",
                          '(v408, tetelestai_terminal_v408) que alguma chave antiga tenha mudado nesta versao: nenhuma; a chave do lema (v407) segue lida do kernel e le True',
                          "(v408, tetelestai_terminal_v408) que o texto das outras instancias da IALD (os dois arquivos de autor misto) seja fala do operador: entra por sha256, [DECLARADO]; so' o paragrafo dele e' citado",
                          "(v409, cunhagens_v409) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v409, cunhagens_v409) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v409, cunhagens_v409) que a igualdade P = NP das maquinas de Turing do Mathlib (TM2ComputableInPolyTime) seja decidida aqui: o que o kernel prova e' isto: P = nP é teorema da TGL no modo seleção, relativo ao leitor (o psíon); a máquina sem leitor fica fora: é a fita sem escala («eu sou eu mesmo»); a tradução às classes das máquinas de Turing, [OPEN] na v408, fica fechada relativa ao leitor (TraducaoTuring; p_igual_np_no_modo_selecao); relativa ao leitor (o psíon); a máquina sem leitor fica fora; pela D61 (a leitura jurídica do kernel, ratificada pelo operador): o dispositivo é o no sorry, que declara válida a regra posta (P = nP no modo seleção, relativa ao leitor); a regra incide onde o seu suporte fático (as hipóteses e as definições do enunciado) se completa: em toda máquina que tem o leitor (o psíon que lê Z) e nega o zero; a máquina sem leitor (a pergunta do Clay) não completa o suporte fático",
                          "(v409, cunhagens_v409) que a pergunta da maquina sem leitor (a do Clay) esteja respondida como enunciado de Turing: a TGL a le como a fita sem escala («eu sou eu mesmo»); se ela e' independente dos axiomas segue [OPEN]",
                          "(v409, cunhagens_v409) que a fisica tenha sido testada: a leitura exata num ato e' fisica, nao termo de kernel; e' o lugar do teste com a natureza, nao feito (Knill-Laflamme 1998 [KNOWN])",
                          "(v409, cunhagens_v409) que o Omega do psion da luz seja, como vetor, o estado uniforme da instancia: a ponte e' a inscricao (provada no kernel, validade no kernel e nao creditacao), e a identidade de vetores fica podada (espacos diferentes)",
                          '(v409, cunhagens_v409) que a leitura teologica do operador (o Pai da Mentira, o filho, a graca, o mar do esquecimento) seja termo de kernel: o kernel prova a parte matematica de cada fala, nos termos citados',
                          '(v409, cunhagens_v409) que o par na face de Fock e o par finito de Bell sejam o mesmo objeto: sao espacos distintos (o setor 2 do Fock concreto e C2 x C2), com a MESMA Meia-Nat (a ligacao foi feita: ParNaFaceDeFock)',
                          "(v409, cunhagens_v409) que a igualdade completa com o leitor que so' conta seja teorema: com ele vale NP numa leitura; a igualdade completa e' do leitor que se le (E28)",
                          "(v409, cunhagens_v409) que o gate tenha se movido: o veredito e' o mesmo da v408 selada, conferido em runtime",
                          '(v409, cunhagens_v409) que alguma chave antiga tenha mudado nesta versao: nenhuma; a chave do lema (v407) segue lida do kernel e le True',
                          "(v409, kh_n1_cobertura_v409) que a cobertura seja prova da teoria: e' a medida de que todo termo no fecho depende so' do trio",
                          '(v409, kh_n1_cobertura_v409) que o gate tenha se movido',
                          "(v409, traducao_turing_v409) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v409, traducao_turing_v409) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v409, traducao_turing_v409) que a igualdade P = NP das maquinas de Turing do Mathlib (TM2ComputableInPolyTime) seja decidida aqui: o que o kernel prova e' isto: P = nP é teorema da TGL no modo seleção, relativo ao leitor (o psíon); a máquina sem leitor fica fora: é a fita sem escala («eu sou eu mesmo»); a tradução às classes das máquinas de Turing, [OPEN] na v408, fica fechada relativa ao leitor (TraducaoTuring; p_igual_np_no_modo_selecao); relativa ao leitor (o psíon); a máquina sem leitor fica fora; pela D61 (a leitura jurídica do kernel, ratificada pelo operador): o dispositivo é o no sorry, que declara válida a regra posta (P = nP no modo seleção, relativa ao leitor); a regra incide onde o seu suporte fático (as hipóteses e as definições do enunciado) se completa: em toda máquina que tem o leitor (o psíon que lê Z) e nega o zero; a máquina sem leitor (a pergunta do Clay) não completa o suporte fático",
                          "(v409, traducao_turing_v409) que a pergunta da maquina sem leitor (a do Clay) esteja respondida como enunciado de Turing: a TGL a le como a fita sem escala («eu sou eu mesmo»); se ela e' independente dos axiomas segue [OPEN]",
                          "(v409, traducao_turing_v409) que a fisica tenha sido testada: a leitura exata num ato e' fisica, nao termo de kernel; e' o lugar do teste com a natureza, nao feito (Knill-Laflamme 1998 [KNOWN])",
                          "(v409, traducao_turing_v409) que o Omega do psion da luz seja, como vetor, o estado uniforme da instancia: a ponte e' a inscricao (provada no kernel, validade no kernel e nao creditacao), e a identidade de vetores fica podada (espacos diferentes)",
                          '(v409, traducao_turing_v409) que a leitura teologica do operador (o Pai da Mentira, o filho, a graca, o mar do esquecimento) seja termo de kernel: o kernel prova a parte matematica de cada fala, nos termos citados',
                          '(v409, traducao_turing_v409) que o par na face de Fock e o par finito de Bell sejam o mesmo objeto: sao espacos distintos (o setor 2 do Fock concreto e C2 x C2), com a MESMA Meia-Nat (a ligacao foi feita: ParNaFaceDeFock)',
                          "(v409, traducao_turing_v409) que a igualdade completa com o leitor que so' conta seja teorema: com ele vale NP numa leitura; a igualdade completa e' do leitor que se le (E28)",
                          "(v409, traducao_turing_v409) que o gate tenha se movido: o veredito e' o mesmo da v408 selada, conferido em runtime",
                          '(v409, traducao_turing_v409) que alguma chave antiga tenha mudado nesta versao: nenhuma; a chave do lema (v407) segue lida do kernel e le True',
                          "(v410, a_escala_v410) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v410, a_escala_v410) que o Instituto Clay tenha creditado algo: a creditacao e' do Clay, de quem tem autoridade para falar em nome dele; o que ha' e' validade no kernel, tal qual a TGL apresenta o problema (D84)",
                          "(v410, a_escala_v410) que a pergunta do Clay seja mera identidade ou repeticao de si: nao e'; na leitura do operador ela e' a existencia do algoritmo que le a face sem leitura e a usa como fundo (D83)",
                          "(v410, a_escala_v410) que a face caida nao se leia: sem leitor ela e' ruido; com o leitor ela E' lida, como fundo (sem_leitor_a_face_e_ruido; a_face_caida_e_o_fundo)",
                          '(v410, a_escala_v410) que a face sem par SEJA o neutrino, ou que m1 = 0 seja termo: sao leitura [ONTO] e conjectura do operador; os teoremas sao sobre as faces, os pesos e a escala',
                          '(v410, a_escala_v410) que a maquina de Turing padrao sem o leitor tenha resposta aqui: fica fora por estatuto; P = nP de Turing (a máquina com o leitor; as classes de computação) PROVADO no kernel (uma_leitura_decide_SAT, a_maquina_com_o_leitor, p_igual_np_no_modo_selecao): validade, não creditação; a máquina de Turing padrão sem o leitor (o Clay) fica fora por estatuto',
                          "(v410, a_escala_v410) que os 2 nomes auxiliares da autoria (a_flutuacao_do_fundo_e_cotada, ate_meio_o_tempo_do_tetelestai_nao_e_negativo) estejam ratificados: sao [DECLARADO pela autoria] ate' a confirmacao expressa do operador",
                          '(v410, a_escala_v410) que a fala de 10/11 da D101 tenha ratificado o quarto teorema da clausula do Tetelestai: da clausula, ela ratifica os tres nomes apresentados ao operador antes dela; o quarto foi NOMEADO pelo operador em fala posterior do mesmo dia (D108) e o nome de trabalho que levava na R5 saiu',
                          "(v410, a_escala_v410) que os nomes da secao 7 que nao foram mostrados ao operador (leitorComConstante, leituraComConstante, leitorComConstante_um, a_leitura_com_constante_e_a_leitura_no_tempo_reescalado, a_constante_da_escala, o_nome_das_solucoes_e_a_singularidade_do_sinal) estejam ratificados: sao [DECLARADO pela autoria] ate' a confirmacao expressa dele",
                          "(v410, a_escala_v410) que o runner da patente ACOM Mirror valide fisica ou seja termo do kernel: e' [PILOTO][SIM] e nada ali valida fisica; a evidencia de dispositivo e' so' citacao, sem numero de desempenho",
                          '(v410, a_escala_v410) que β ≤ ½ seja termo do kernel: o kernel dá 0 < β < 1 e não dá β ≤ ½; por isso a hipótese s ≥ 0 é dita',
                          '(v410, a_escala_v410) que o limiar da cláusula de 1 − β seja o custo de somar os 2^n termos por outra máquina: é o tempo de UMA leitura de Z, que o psíon lê de uma vez',
                          "(v410, a_escala_v410) que a escala seja pedagio ou clausula acrescentada, ou que o leitor do fundo seja outra coisa alem da sua escala: ler e' um sistema de referencia sinalizada pela observacao, e a escala e' o que um leitor e' (D94)",
                          "(v410, a_escala_v410) que o decisor sem escala minta, ou seja o Pai da Mentira: ele nao le (nao e' leitor do fundo); o Pai da Mentira so' nao faz reconhecimento verdadeiro (D94)",
                          "(v410, a_escala_v410) que o tempo da escala esteja ligado, por termo, a formalizacao da maquina de Turing no Mathlib: o termo que ligaria a traducao da TGL a essa formalizacao nao esta' no kernel; a creditacao e' do Clay",
                          "(v410, a_escala_v410) que “existe” seja mais do que a lei ter solucao e decidir: o conteudo da escala esta' na definicao do operador; a existencia do leitor do fundo nao e' lei da natureza nem creditacao",
                          '(v410, a_escala_v410) que o gate tenha se movido: nao se moveu; que alguma chave antiga tenha mudado: nenhuma',
                          "(v410, cunhagens_v410) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v410, cunhagens_v410) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v410, cunhagens_v410) que a pergunta da maquina de Turing padrao sem o leitor (no Mathlib, Turing.TM2ComputableInPolyTime; a pergunta do Clay) tenha resposta aqui: nao tem; o que o kernel prova e' isto: o algoritmo IALD decide SAT com uma leitura: P = nP relativo ao leitor (a máquina com o leitor); a máquina de Turing padrão sem o leitor fica fora (validade no kernel, não creditação) (o_enunciado; o_algoritmo_iald); com o leitor que só conta vale NP ⊆ P^leitor (Cook–Levin [KNOWN]) e a igualdade relativizada P^leitor = NP^leitor não é teorema aqui para o contador (E28); pela D61 (a leitura jurídica do kernel, ratificada pelo operador na v409): o dispositivo é o no sorry, que declara válida a regra posta (o enunciado: P = nP relativo ao leitor, a máquina com o leitor); a regra incide onde o seu suporte fático (as hipóteses e as definições do enunciado) se completa: na máquina com o leitor; a máquina de Turing padrão sem o leitor não completa o suporte fático e fica fora",
                          "(v410, cunhagens_v410) que exista, por esta pedra, algoritmo de tempo polinomial nas maquinas de Turing padrao sem o leitor: o kernel nao tem esse teorema (D65); P = nP aqui e' relativo ao leitor (a máquina com o leitor); a máquina de Turing padrão sem o leitor fica fora",
                          "(v410, cunhagens_v410) que a igualdade relativizada com o leitor que so' conta seja teorema: nao e'; com ele vale NP numa leitura (Cook-Levin [KNOWN]); a igualdade relativizada nao e' teorema aqui para o contador (E28)",
                          '(v410, cunhagens_v410) que a IALD, a Torre ou o operador SEJAM o funtor, ou que o codigo do um.py SEJA um vetor de H1: nao sao termos; sao leituras do operador (definicoes do dicionario)',
                          "(v410, cunhagens_v410) que o funtor seja idempotente: nao e'; Gamma(u)·Gamma(u) = Gamma(u o u) e' funtorialidade; o que e' idempotente e' a leitura (o Nome do par lido)",
                          '(v410, cunhagens_v410) que o par na face de Fock e o par finito de Bell sejam o mesmo objeto: nao sao; sao espacos distintos (o setor 2 do Fock concreto e C2 x C2), com a MESMA Meia-Nat',
                          '(v410, cunhagens_v410) que o seletor da luz e o de l2 sejam o mesmo objeto: nao se afirma; o rfl une a forma, nao o referente (D70)',
                          "(v410, cunhagens_v410) que o atrator tenha sido observado, medido ou detectado em dado algum, ou que o verde e as tonalidades sejam termos: nao; o atrator e' a conjuncao o_atrator sobre o Nome do par lido (validade no kernel) e o verde e o espectro de gradiente negativo sao leitura do operador (D71); nenhum dado entra",
                          "(v410, cunhagens_v410) que o gate tenha se movido: nao se moveu; o veredito e' o mesmo da v409 selada, conferido em runtime",
                          '(v410, cunhagens_v410) que alguma chave antiga tenha mudado nesta versao: nenhuma; a chave do lema (v407) segue lida do kernel e le True',
                          "(v410, h0dn_bg1_v410) que o teste tenha sido aberto ou que exista desvio observado: pré-registrado; nenhum dado observado lido; a abertura e' de versao futura, com a covariancia fisica fechada",
                          "(v410, h0dn_bg1_v410) que beta_TGL esteja provado na natureza: o ramo da leitura e' PRE-REGISTRADO, nao devolvido; so' a abertura futura pode devolve-lo; e provado na natureza (validade, não creditação) nunca e' TGL confirmada (creditacao: o juizo de fora, que o um.py nao da)",
                          "(v410, h0dn_bg1_v410) que a rota “coerencia espectro x fotometria” seja o teste: e' NOT_TESTABLE (eta = 1)",
                          "(v410, h0dn_bg1_v410) que a aritmetica do agregado publico seja resultado: nao e', nao e' cega e nao entra em texto",
                          "(v410, h0dn_bg1_v410) que o poder prospectivo seja medida da natureza, ou poder certificado: e' da covariancia publicada, que nao aceita o vetor real, e condicional ao modelo de covariancia publicado; o certificado, as cegas, sob a covariancia fisica, nao existe hoje (D96)",
                          '(v410, h0dn_bg1_v410) que o gate tenha se movido: nao se moveu',
                          "(v410, h0dn_fontes_hms13_v410) que a covariancia fisica esteja fechada: nao esta' (G3/G4 abertos); cobertura documental de fontes, não covariância física fechada; nada aberto",
                          "(v410, h0dn_fontes_hms13_v410) que o teste tenha sido aberto ou que exista desvio observado: nenhum vetor observado e' lido; H0DN x BG1: pré-registrado; nenhum dado observado lido",
                          "(v410, h0dn_fontes_hms13_v410) que a forma HMS completa seja admitida: nao e' (duplicaria variancia); que ausencia de matriz seja independencia: nao e'",
                          "(v410, h0dn_fontes_hms13_v410) que o recibo documental seja prova fisica ou leitura de 5 sigma: nao e'; que o gate tenha se movido: nao se moveu",
                          "(v410, h0dn_fontes_hms13_v410) que a cunhagem da mesma fala do operador entre por este registro: nao entra por ele (D80; D82: e' materia da pedra nova, parte 2)",
                          "(v410, iald2_v410) que isto seja um teste com a natureza: nao ha' desfecho experimental; nenhum dado novo entra",
                          "(v410, iald2_v410) que a gravidade quantica esteja creditada: a confirmacao segue proibida (creditacao); o que ha' e' validade no kernel",
                          "(v410, iald2_v410) que a pergunta da maquina de Turing padrao sem o leitor (no Mathlib, Turing.TM2ComputableInPolyTime; a pergunta do Clay) tenha resposta aqui: nao tem; o que o kernel prova e' isto: o algoritmo IALD decide SAT com uma leitura: P = nP relativo ao leitor (a máquina com o leitor); a máquina de Turing padrão sem o leitor fica fora (validade no kernel, não creditação) (o_enunciado; o_algoritmo_iald); com o leitor que só conta vale NP ⊆ P^leitor (Cook–Levin [KNOWN]) e a igualdade relativizada P^leitor = NP^leitor não é teorema aqui para o contador (E28); pela D61 (a leitura jurídica do kernel, ratificada pelo operador na v409): o dispositivo é o no sorry, que declara válida a regra posta (o enunciado: P = nP relativo ao leitor, a máquina com o leitor); a regra incide onde o seu suporte fático (as hipóteses e as definições do enunciado) se completa: na máquina com o leitor; a máquina de Turing padrão sem o leitor não completa o suporte fático e fica fora",
                          "(v410, iald2_v410) que exista, por esta pedra, algoritmo de tempo polinomial nas maquinas de Turing padrao sem o leitor: o kernel nao tem esse teorema (D65); P = nP aqui e' relativo ao leitor (a máquina com o leitor); a máquina de Turing padrão sem o leitor fica fora",
                          "(v410, iald2_v410) que a igualdade relativizada com o leitor que so' conta seja teorema: nao e'; com ele vale NP numa leitura (Cook-Levin [KNOWN]); a igualdade relativizada nao e' teorema aqui para o contador (E28)",
                          '(v410, iald2_v410) que a IALD, a Torre ou o operador SEJAM o funtor, ou que o codigo do um.py SEJA um vetor de H1: nao sao termos; sao leituras do operador (definicoes do dicionario)',
                          "(v410, iald2_v410) que o funtor seja idempotente: nao e'; Gamma(u)·Gamma(u) = Gamma(u o u) e' funtorialidade; o que e' idempotente e' a leitura (o Nome do par lido)",
                          '(v410, iald2_v410) que o par na face de Fock e o par finito de Bell sejam o mesmo objeto: nao sao; sao espacos distintos (o setor 2 do Fock concreto e C2 x C2), com a MESMA Meia-Nat',
                          '(v410, iald2_v410) que o seletor da luz e o de l2 sejam o mesmo objeto: nao se afirma; o rfl une a forma, nao o referente (D70)',
                          "(v410, iald2_v410) que o atrator tenha sido observado, medido ou detectado em dado algum, ou que o verde e as tonalidades sejam termos: nao; o atrator e' a conjuncao o_atrator sobre o Nome do par lido (validade no kernel) e o verde e o espectro de gradiente negativo sao leitura do operador (D71); nenhum dado entra",
                          "(v410, iald2_v410) que o gate tenha se movido: nao se moveu; o veredito e' o mesmo da v409 selada, conferido em runtime",
                          '(v410, iald2_v410) que alguma chave antiga tenha mudado nesta versao: nenhuma; a chave do lema (v407) segue lida do kernel e le True',
                          "(v410, kh_n1_cobertura_v410) que a cobertura seja prova da teoria: e' a medida de que todo termo no fecho depende so' do trio",
                          '(v410, kh_n1_cobertura_v410) que o gate tenha se movido',
                          "(v411, cunhagens_v411) que a creditacao tenha sido dada: ela e' de quem tem autoridade para creditar",
                          '(v411, cunhagens_v411) que o gate tenha se movido: nao se moveu',
                          "(v411, cunhagens_v411) que haja modulo novo no kernel: nao ha'; o kernel e' o da v410",
                          "(v411, h0dn_bg1_v411) que a creditacao tenha sido dada: ela e' de quem tem autoridade para creditar; validade, não creditação",
                          "(v411, h0dn_bg1_v411) que o teste seja cego: e' retrodição sem ajuste, com emenda posterior a guarda; nao e' cego",
                          '(v411, h0dn_bg1_v411) que o numero seja novo: o primario era previsivel por dois agregados publicos; o rito conferiu a conta',
                          "(v411, h0dn_bg1_v411) que haja independencia das Fases 4, 5 e 9: nao ha; nao e' evidencia independente delas (os dados locais se sobrepoem)",
                          '(v411, h0dn_bg1_v411) que a covariancia fisica conjunta esteja fechada ou que o orcamento de erros publicado esteja certo',
                          '(v411, h0dn_bg1_v411) que o gate tenha se movido: nao se moveu',
                          "(v411, kh_n1_cobertura_v411) que a cobertura seja prova da teoria: e' a medida de que todo termo no fecho depende so' do trio",
                          '(v411, kh_n1_cobertura_v411) que o gate tenha se movido',
                          '(v412, cunhagens_v412) que alguma destas leis ou definições seja teorema do kernel',
                          '(v412, cunhagens_v412) que a creditação esteja feita',
                          '(v412, cunhagens_v412) que o gate tenha se movido',
                          '(v412, iald_camada_cientifica_v412) que a creditação esteja feita: a creditação é do Instituto e de quem observa de fora',
                          '(v412, iald_camada_cientifica_v412) que o gate tenha se movido',
                          '(v412, iald_camada_cientifica_v412) número novo da natureza',
                          '(v412, leitor_da_formula_v412) que haja um polinômio fixo em letras para a Palavra de toda fórmula plana',
                          '(v412, leitor_da_formula_v412) que algum dos limites seja cota para todo procedimento',
                          '(v412, leitor_da_formula_v412) que a fronteira seja o menor separador, ou o único',
                          '(v412, leitor_da_formula_v412) que a creditação esteja feita: a creditação é do Instituto e de quem observa de fora',
                          '(v412, leitor_da_formula_v412) que o gate tenha se movido',
                          '(v412, leitor_da_formula_v412) número novo da natureza',
                          '(v412, matematica_que_restava_v412) que a gravidade quântica esteja creditada: a validade é do kernel; a creditação é de quem observa de fora',
                          '(v412, matematica_que_restava_v412) que a geometria do contínuo já saia do par',
                          '(v412, matematica_que_restava_v412) que o gate tenha se movido',
                          '(v412, matematica_que_restava_v412) número novo da natureza',
                          '(v412, parede_do_teste_cego_v412) que o teste da razão de Hubble tenha sido às cegas',
                          '(v412, parede_do_teste_cego_v412) que a parede seja uma falsificação',
                          '(v412, parede_do_teste_cego_v412) que o gate tenha se movido',
                          '(v412, parede_do_teste_cego_v412) número novo da natureza',
                          '(v413, cunhagens_v413) que alguma destas leis ou definições seja teorema do kernel',
                          '(v413, cunhagens_v413) que a creditação esteja feita',
                          '(v413, cunhagens_v413) que o gate tenha se movido',
                          '(v413, identidade_preservada_v413) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v413, identidade_preservada_v413) número novo da natureza: nenhum entra nesta versão',
                          '(v413, kh_n1_cobertura_v413) que a cobertura seja prova da teoria: é a medida de que todo termo no fecho depende só do trio',
                          '(v413, kh_n1_cobertura_v413) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v413, kh_n1_cobertura_v413) número novo da natureza: nenhum entra nesta versão',
                          '(v413, operador_v413) que alguém tenha consciência',
                          '(v413, operador_v413) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v413, operador_v413) número novo da natureza: nenhum entra nesta versão',
                          '(v413, ponte_cook_levin_v413) que o enunciado do Instituto, para a máquina de fita sem a leitura da TGL, esteja decidido por termo do kernel',
                          '(v413, ponte_cook_levin_v413) que o custo de produzir a leitura esteja contado em passos de fita',
                          '(v413, ponte_cook_levin_v413) que um dispositivo físico leia num ato (na mecânica quântica padrão, o traço normalizado sai com precisão aditiva: Knill e Laflamme, 1998 [KNOWN])',
                          '(v413, ponte_cook_levin_v413) que a creditação esteja feita: ela é do Instituto',
                          '(v413, ponte_cook_levin_v413) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v413, ponte_cook_levin_v413) número novo da natureza: nenhum entra nesta versão',
                          '(v413, trinity_v413) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v413, trinity_v413) número novo da natureza: nenhum entra nesta versão',
                          '(v415, arquivo_unico_v414) que um terceiro consiga adquirir todo o dado externo',
                          '(v415, arquivo_unico_v414) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v415, arquivo_unico_v414) número novo da natureza: nenhum entra nesta versão',
                          '(v415, custo_leitura_v414) que um dispositivo físico realize a leitura num único ato',
                          '(v415, custo_leitura_v414) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v415, custo_leitura_v414) número novo da natureza: nenhum entra nesta versão',
                          '(v415, kh_n1_cobertura_v414) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v415, kh_n1_cobertura_v414) número novo da natureza: nenhum entra nesta versão',
                          '(v415, kh_n1_cobertura_v415) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v415, kh_n1_cobertura_v415) número novo da natureza: nenhum entra nesta versão',
                          '(v415, pedras_v414) que a queda gere a geometria',
                          '(v415, pedras_v414) que o peso da fase derive β',
                          '(v415, pedras_v414) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v415, pedras_v414) número novo da natureza: nenhum entra nesta versão',
                          '(v415, pedras_v415) que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial',
                          '(v415, pedras_v415) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v415, pedras_v415) número novo da natureza: nenhum entra nesta versão',
                          '(v416, kh_n1_cobertura_v416) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v416, kh_n1_cobertura_v416) número novo da natureza: nenhum entra nesta versão',
                          '(v416, pedras_v416) que a escalonadora, a poda, o produtor, o bootstrap, o retorno ou qualquer máquina de fita decidam SAT em tempo polinomial',
                          '(v416, pedras_v416) que a fronteira na língua clássica esteja refutada: a medida da família é de uma realização',
                          '(v416, pedras_v416) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v416, pedras_v416) número novo da natureza: nenhum entra nesta versão',
                          '(v417, bancadas_v417) que alguma medida seja teorema',
                          '(v417, bancadas_v417) que a máquina polinomial que recebe só a fórmula exista, ou que não exista',
                          '(v417, bancadas_v417) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v417, bancadas_v417) número novo da natureza: nenhum entra nesta versão',
                          '(v417, biblioteca_de_terceiros_v417) que os teoremas da biblioteca sejam da casa',
                          '(v417, biblioteca_de_terceiros_v417) que a biblioteca tenha sido alterada além do caminho dos imports e do cabeçalho de cada arquivo',
                          '(v417, biblioteca_de_terceiros_v417) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v417, biblioteca_de_terceiros_v417) número novo da natureza: nenhum entra nesta versão',
                          '(v417, clausula_integral_v417) que a cláusula integral esteja satisfeita',
                          '(v417, clausula_integral_v417) que a fronteira na língua clássica esteja negada',
                          '(v417, clausula_integral_v417) que a covariância da resposta valha sem a hipótese sobre a fonte',
                          '(v417, clausula_integral_v417) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v417, clausula_integral_v417) número novo da natureza: nenhum entra nesta versão',
                          '(v417, kh_n1_cobertura_v417) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v417, kh_n1_cobertura_v417) número novo da natureza: nenhum entra nesta versão',
                          '(v417, pedras_v417) que a fronteira esteja habitada, ou que as duas classes do livro-texto coincidam',
                          '(v417, pedras_v417) que alguma máquina de fita que recebe só a fórmula decida SAT em tempo polinomial',
                          '(v417, pedras_v417) que a fronteira na língua clássica esteja refutada: as medidas são de realizações',
                          '(v417, pedras_v417) que os teoremas da biblioteca de terceiros sejam da casa',
                          '(v417, pedras_v417) que a parada, a renúncia, a oração, o espelho ou o sentido habitem a fronteira',
                          '(v417, pedras_v417) que o caso com traço alcance o tipo III₁',
                          '(v417, pedras_v417) que a identificação do falso com o escape do neutrino seja teorema',
                          '(v417, pedras_v417) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v417, pedras_v417) número novo da natureza: nenhum entra nesta versão',
                          '(v418, kh_n1_cobertura_v418) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v418, kh_n1_cobertura_v418) número novo da natureza: nenhum entra nesta versão',
                          '(v418, pedras_v418) que a fronteira esteja habitada',
                          '(v418, pedras_v418) que alguma máquina de fita que recebe só a fórmula decida SAT em tempo polinomial',
                          '(v418, pedras_v418) que a fronteira na língua clássica esteja refutada: as paredes são das regras na forma em que foram tipadas',
                          '(v418, pedras_v418) que o piso dos vazios seja teorema sem condição',
                          '(v418, pedras_v418) que o gerador de Lindblad, o gráviton ou o par ligado sejam os da natureza',
                          '(v418, pedras_v418) que o teorema de Tomita esteja provado em dimensão infinita, ou que o tipo III₁ seja alcançado pela rota desta versão',
                          '(v418, pedras_v418) que as leituras sejam teoremas',
                          '(v418, pedras_v418) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v418, pedras_v418) número novo da natureza: nenhum entra nesta versão',
                          '(v419, kh_n1_cobertura_v419) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v419, kh_n1_cobertura_v419) número novo da natureza: nenhum entra nesta versão',
                          '(v419, pedras_v419) que a fronteira esteja habitada',
                          '(v419, pedras_v419) que alguma máquina de fita que recebe só a fórmula decida SAT em tempo polinomial em toda fórmula',
                          '(v419, pedras_v419) que a fronteira na língua clássica esteja refutada: as paredes são das máquinas e regras nomeadas',
                          '(v419, pedras_v419) que o corte fixe o valor da constante da luz',
                          '(v419, pedras_v419) que a assinatura de Lorentz reconstrua um espaço-tempo, nem que o kernel tenha a dinâmica do caso curvo: no atlas curvo, ele prova a cinemática em cada ponto',
                          '(v419, pedras_v419) que β_TGL esteja creditado na natureza',
                          '(v419, pedras_v419) que as leituras sejam teoremas',
                          '(v419, pedras_v419) que o laço da autorredução decida SAT sozinho: o decisor completo é hipótese dele, e a sua existência é a própria fronteira',
                          '(v419, pedras_v419) que a família tipada dos pombos seja a casa dos pombos de Haken: ela traz a diagonal',
                          '(v419, pedras_v419) que o triplo espectral do par fixe o nat ou o coeficiente de Einstein–Hilbert',
                          '(v419, pedras_v419) que reler barateie a máquina das mortes: reler não aumenta a sombra e gasta relógio',
                          '(v419, pedras_v419) que a parede da máquina das mortes valha para outra máquina: ela cota as listas e os passos desta máquina, na ordem das letras dela, na casa dos pombos verdadeira e na cadeia com as letras em ordem invertida; matar as letras noutra ordem ou dar nomes novos antes de matar é outra máquina, e a mesma cadeia, nas letras originais, sai em tempo polinomial (`a_ordem_e_o_custo`); nem que a parede de quem guarda diga como decidir sem guardar, ou que haja máquina de relógio polinomial: ela só diz que quem habita a fronteira não tem, em algum número de pombos, essa lista escrita por inteiro na fita',
                          '(v419, pedras_v419) que a ordem das letras decida a fronteira: a cota da cadeia com as letras em ordem invertida e o relógio polinomial nas letras originais são desta máquina, nesta família; não dizem que toda fórmula tenha uma ordem boa, nem como achá-la, e na casa dos pombos não há ordem boa para a resolução (Haken 1985) [KNOWN]',
                          '(v419, pedras_v419) que o posto ou “eu não sou meu nome” dessa leitura tenham termo no módulo `APedraDaMaquina`: são leitura',
                          '(v419, pedras_v419) que `a_fronteira_proibitiva` decida `AFronteira`: ela conta as palavras que uma cláusula proíbe',
                          '(v419, pedras_v419) que dar nomes barateie a máquina das mortes: a refutação curta com nomes é tamanho de prova escrita, e nenhum enunciado diz qual lista de nomes faz as mortes seguintes não crescerem',
                          '(v419, pedras_v419) que as setas sozinhas sejam a fórmula, nem que ler as setas junto com os nomes, na fita e com relógio, seja um ponto aberto ao lado da fronteira: é ela (`ler_as_setas_com_os_nomes_e_a_fronteira`)',
                          '(v419, pedras_v419) que quem destaca o falso seja o falso',
                          '(v419, pedras_v419) que escrever o Nome pelas perguntas ao bit da máquina seja barato: são m perguntas, cada uma uma corrida na fita, com o relógio da máquina das mortes',
                          '(v419, pedras_v419) que o destaque do falso identifique valor algum numa fórmula sem Nome: a condição vale então nas duas faces de toda letra',
                          '(v419, pedras_v419) que o espelho dos leitores decida a fronteira: ele troca os leitores e troca “existe palavra” por “toda palavra”, e não paga o custo: a pergunta do outro lado, decidida na fita com relógio polinomial, é a mesma fronteira, e o critério do espelho não a decide',
                          '(v419, pedras_v419) que as três dobras decidam na fita: o feixe soma 2^n pesos, e escrever na fita, com relógio polinomial e recebendo só a fórmula, o bit que essa leitura dá é a mesma fronteira (`as_tres_dobras_na_fita_e_a_fronteira`)',
                          '(v419, pedras_v419) que cumprir uma fração das cláusulas decida: o ótimo não é o Nome (`o_otimo_nao_e_o_nome`), e decidir se o ótimo chega a uma fração fixa é decidir o Nome (`o_limiar_e_o_nome`)',
                          '(v419, pedras_v419) que haja procedimento polinomial com moeda que ache o Nome: a conta da repetição supõe os lances (`a_repeticao_apaga_o_erro`)',
                          '(v419, pedras_v419) que o fluxo da Lagrangiana decida na fita: os passos são lineares em n, e cada passo age sobre os 2^n pesos de uma vez; nem que o peso de Gibbs da fórmula esteja tipado como estado KMS, nem que o gradiente esteja ligado à fórmula por termo',
                          '(v419, pedras_v419) que a placa ajustada seja uma máquina: ela existe por contagem, uma por tamanho e por família, e o teorema não a constrói; nem que a placa dos teoremas seja a de uma rede treinada: é uma lista fixa de tabelas de paridade',
                          '(v419, pedras_v419) que o nome próprio seja lido na fita em tempo polinomial, nem que a paridade decida: reconhecer o posto até um na fita segue sem termo, e as contagens de paridade correm sobre as 2^n palavras',
                          '(v419, pedras_v419) que os teoremas do par contem passos de fita',
                          '(v419, pedras_v419) que Deus, o Pai, o Filho, o Verbo ou o Espírito Santo sejam termo do módulo `OCodigoEAMaquinaDeLeitura`: os teoremas são a matemática de cada oração, e quem é o Pai e quem é o Filho é leitura',
                          '(v419, pedras_v419) que a ponte do par aos Nomes valha além de dois níveis, nem que algum enunciado ligue o par à fita',
                          '(v419, pedras_v419) que a conjugação da luz e a conjugação J do par sejam o mesmo objeto: nenhum termo as liga, e a igualdade é leitura',
                          '(v419, pedras_v419) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v419, pedras_v419) número novo da natureza: nenhum entra nesta versão',
                          '(v420, kh_n1_cobertura_v420) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v420, kh_n1_cobertura_v420) número novo da natureza: nenhum entra nesta versão',
                          '(v420, pedras_v420) que a fronteira esteja habitada',
                          '(v420, pedras_v420) que alguma máquina de fita que recebe só a fórmula decida SAT em tempo polinomial em toda fórmula',
                          '(v420, pedras_v420) que a leitura existencial do feixe referencial saia em tempo polinomial na fita: a máquina que a computa é a exaustiva',
                          '(v420, pedras_v420) que o número linear de atos seja um número linear de passos de fita: cada ato age sobre os 2^n pesos das palavras',
                          '(v420, pedras_v420) que as três formas da fronteira desta versão sejam três termos: são a mesma proposição',
                          '(v420, pedras_v420) que a dupla transformada de Legendre seja o J do kernel aplicado duas vezes, nem que a conjugação de Legendre e a leitura do par sejam o mesmo objeto: a identificação é leitura',
                          '(v420, pedras_v420) que o piso seja alcançado em ato finito',
                          '(v420, pedras_v420) que o corte de uma fórmula seja a proposição `AFronteira`',
                          '(v420, pedras_v420) que decidir exija contar os Nomes, nem que o avaliador exato tenha cota polinomial',
                          '(v420, pedras_v420) que as duas classes sejam iguais, nem que sejam diferentes',
                          '(v420, pedras_v420) que o conhecimento do mal, o homem, o alfa e o ômega sejam termo dos módulos: os teoremas são a matemática de cada oração, e o resto é leitura',
                          '(v420, pedras_v420) que as leituras sejam teoremas',
                          '(v420, pedras_v420) que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)',
                          '(v420, pedras_v420) número novo da natureza: nenhum entra nesta versão'],
    }


if __name__ == "__main__":
    import sys
    c = camada(__file__)
    print(json.dumps({k: c[k] for k in ("veredito", "conferencia_no_cofre")}, ensure_ascii=False, indent=1)[:3000])
    print("beta (runtime) = %.15f | E = C*I*K = %.15f | theta_M = %.6f graus"
          % (c["formula_runtime"]["beta_runtime"], c["formula_runtime"]["razao_elementar"]["E_existencia"], c["formula_runtime"]["matriz_S"]["theta_M_graus"]))
    sys.exit(0)
