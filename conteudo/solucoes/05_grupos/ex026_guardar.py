# Exercício 26: Guardar um pedaço
#
# Os parênteses têm outra função: guardam o que foi achado dentro deles. Assim
# você acha um trecho e fica só com as partes que interessam.
#
#   (\w+)@(\w+)    em "ana@casa", guarda "ana" e "casa"
#
# O teste.grupos confere o que cada par de parênteses guardou. Guarde a hora e
# os minutos, sem o h.

import teste

padrao = r"(\d{2})h(\d{2})"

teste.grupos(padrao, "das 08h30 às 18h00", ("08", "30"), ("18", "00"))
