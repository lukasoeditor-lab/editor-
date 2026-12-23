# Automação do Drive: Eron e Alexandre

> Data: 2026-12-23 · Tipo: anotação · Status: concluída

**Resumo:** comecei o fluxo de automação. Os cortes do Eron e do Alexandre foram editados e subiram como prévia em CORTES-EDITADOS, com nota, capa e legenda. O Railson ganhou a versão com Deep Pain.

- **Feito:**
  - EDITANDO.txt nas duas tarefas;
  - os dois vídeos renderizados e conferidos (folhas de quadros, LUFS);
  - pastas de entrega criadas com prévia 720p, capa e notas.txt.
- **Limite:** o conector do Drive sobe no máximo ~7 MB. O vídeo cheio vai pelo chat.
- **Próximo:** aguardar a conferência da Muse e a aprovação do Lukas. Olhar CORTES-PARA-EDITAR por novas tarefas e CORRECAO-XX.

## Tarde: Wilton "Tem muita boca" e Eron "Quem feriu foi Pedro"

- **Wilton:** fiz o corte do pacote mesclado (transmissão + celular). O Lukas viu o pregador saindo do centro. A causa era o segundo seguidor (`alvo: esq`) pegando os homens sentados. Na v2 a transmissão fica com quadro fixo até 71 s e o celular com zoom mais aberto. A prévia v2 está no Drive e a v1 foi mantida.
- **Eron:** tarefa da fila. O apoio do Pedro, que aparecia ~1 s, foi estendido para ~3,5 s visíveis. As diferenças de transcrição foram anotadas nas notas da prévia.
- **Pendente:** o Lukas disse que são 2 vídeos do Wilton, mas o pacote só tinha um. Pedi o link do segundo.

## Noite: Wilton v3 e 2º corte do Wilton

- Wilton "Tem muita boca": v3 refeita a partir do mesclado v3 do pacote (celular inteiro, lábio sincronizado, reação das mãozinhas no fim). Nova regra em `06-metodo/regras.md`: a reação do público no fim nunca se corta.
- Wilton "A brasa tinha endereço certo" (2º corte, fila `1yjqUgL58-tTjPq3RUDYn9qzsTpAa5Vmr`): prévia em CORTES-EDITADOS (`1BWXSknqXjsJX3mIuQxvjTQrdWDShRCSj`). Detalhes em `04-projetos/2026-12-23-wilton-brasa-endereco-certo/corte.md`.
- Aprendizados:
  - `alvo: "alto"` no `base_w8.py` pega quem está em pé no púlpito.
  - A correção de palavra (`fix`) só vale ao montar a base. Para corrigir depois, edite `c/ws.json` e rode de novo da legenda em diante.
  - Não reaproveite nome de arquivo no scratchpad para esperar render: um arquivo antigo com o mesmo nome fez a espera voltar na hora.

## Noite (2): capa do Wilton e Jonathan

- Capa nova do Wilton "Brasa" com a foto real (a do pacote era um rosto de IA). Script em `04-projetos/2026-12-23-wilton-brasa-endereco-certo/capa.py`.
- Jonathan (Jota) "coração 24
## Noite (2): capa do Wilton e Jonathan

- Capa nova do Wilton "Brasa" com a foto real (a do pacote era um rosto de IA). Script em `04-projetos/2026-12-23-wilton-brasa-endereco-certo/capa.py`.
- Jonathan (Jota) "coração 24%": prévia em CORTES-EDITADOS. O `corta` agora é aplicado sem margem (`_menos()` no `base_w8.py` da variante `er3_jonathan`).
- O Read deu "arquivo não existe" para imagens do scratchpad que existiam. Gerar de novo com outro nome resolveu.
