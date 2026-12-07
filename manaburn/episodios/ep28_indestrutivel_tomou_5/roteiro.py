"""MB-EP28 «Um indestrutível bloqueou. Mesmo assim, entraram 5 de dano.» — falas (legenda) e tts.
Roteiro do fundador (07/12/2026); mudanças registadas na ficha: «Lê a carta.» antes da virada do Mana,
«Na tua mesa» → «Na sua mesa» (PT-BR), falas distribuídas entre Burn (gancho, defensor, pergunta) e Mana (regra, scanner).
"""
FALAS = [
 ("B1", "Ele bloqueou com um *indestrutível*… e tomou *CINCO!*"),
 ("B2", "Pronto. O esquilo *segura*."),
 ("M1", "Lê a carta. Só tem um detalhe: o dinossauro *atropela*."),
 ("M2", "*Seis* de poder. *Um* de resistência. Sobram *cinco*."),
 ("M3", "Indestrutível impede a destruição, mas não muda o *dano* *letal*: *um* basta para o Toski, e o resto *passa*."),
 ("B3", "Na sua mesa, indestrutível devia segurar tudo: *sim* ou *não*?"),
 ("M4", "Escaneei os dois no *BINDER*. A mesa esquece; a coleção, não."),
]
TTS = {
 "B": "[shouting] Ele bloqueou com um indestrutível… e tomou CINCO! [long pause] [smug] Pronto. O esquilo segura. "
      "[long pause] [excited] Na sua mesa, indestrutível devia segurar tudo: sim ou não?",
 "M": "[deadpan] Lê a carta. Só tem um detalhe: o dinossauro atropela. [long pause] [deadpan] Seis de poder. Um de resistência. "
      "Sobram cinco. [long pause] [calm] Indestrutível impede a destruição, mas não muda o dano letal: um basta para o Tóski, "
      "e o resto passa. [long pause] [calm] Escaneei os dois no Báinder. A mesa esquece; a coleção, não.",
}
