"""Confere o classificador de normas com ementas reais. Uso: python scripts/testar_categoria.py"""
from coletar import categoria

O = "Políticas públicas e outros"
CASOS = [
    ("Institui o “Dia do Pedreiro” no Estado do Amazonas.", "Data comemorativa"),
    ("INCLUI a Semana do Turismo Rural no Calendário Turístico Oficial do Estado do Amazonas.", "Data comemorativa"),
    ("Institui a Semana Estadual da Ética e Cidadania.", "Data comemorativa"),
    ("Institui o Março Borgonha como mês de conscientização sobre o Mieloma Múltiplo.", "Data comemorativa"),
    ("Altera a Lei nº 4.632, que: “INSTITUI o Dia Estadual do Combate ao Preconceito”", O),
    ("Institui a Campanha sobre Educação de Jovens e Adultos, a ser realizada durante o mês de maio", O),
    ("Concede Título de Cidadã do Amazonas a Sra. Fulana.", "Título honorífico"),
    ("CONFERE o Título de “Capital Estadual do Guaraná” ao Município de Maués", "Título honorífico"),
    ("Confere ao Muni­cípio de Autazes o Tí­tulo de Capital Estadual do Cupuaçu.", "Título honorífico"),
    ("REVOGA a Lei n. 6.903 que concede o Título de Cidadão do Amazonas", O),
    ("Dispõe sobre a conscientização e estímulo à regularização do título de eleitor", O),
    ("Dispõe sobre a proibição de concessão de medalhas, honrarias, prêmios ou títulos honoríficos", O),
    ("Concede Título de Utilidade Pública a Associação Comunitária", "Utilidade pública"),
    ("Declara como de Utilidade Pública o Instituto Promovendo Cidadania", "Utilidade pública"),
    ("Concede a Medalha Ruy Araújo ao Senhor Fulano", "Honraria"),
    ("Dispõe sobre a implementação do diploma digital no âmbito do Estado", O),
    ("Dá ao Centro de Inclusão Sensorial da Assembleia o nome de “Dr. Fulano”.", "Denominação"),
    ("“_Denomina de RUA RONDÔNIA” a via pública paralela a Rua Alagoas", "Denominação"),
    ("DISPÕE sobre a denominação da praça localizada na Alameda Pico das Águas", "Denominação"),
    ("Institui diretrizes de prevenção da violência denominada Rede Educativa", O),
    ("APROVA a indicação do nome de Fulano como membro titular do Conselho Penitenciário", O),
]
erros = [(e, c, categoria(e)) for e, c in CASOS if categoria(e) != c]
for e in erros:
    print("ERRO: %s\n  esperado: %s\n  obtido: %s" % e)
assert not erros, f"{len(erros)} de {len(CASOS)} casos falharam"
print(f"{len(CASOS)} casos corretos")
