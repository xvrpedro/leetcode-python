'''
String Compression
https://leetcode.com/problems/string-compression/?envType=study-plan-v2&envId=leetcode-75

Ideia: percorrer a lista e comprimir os caracteres repetidos, retornando o tamanho da lista comprimida.

Como cheguei: 1) li o exercício e primeiro fui montando o código com base no que dizia o enunciado;
2) criei a primeira estrutura de controle de fluxo (if/else) para verificar se a lista tem apenas 1 item (utilizei extend pela primeira
vez) caso contrário, criei a segunda estrutura de controle de fluxo (for) para percorrer a lista e agrupar os caracteres consecutivos;
3) criei a segunda estrutura de controle de fluxo (for) para percorrer a lista e agrupar os caracteres consecutivos;
4) pesquisei sobre a função groupby e utilizei ela para agrupar os caracteres consecutivos;
5) criei a terceira estrutura de controle de fluxo (if) para verificar se a quantidade de caracteres agrupados é maior que 1, caso seja, 
utilizei extend para adicionar a quantidade de caracteres agrupados na lista comprimida;
5) utilizei o slice para substituir a lista original pela lista comprimida;
6) retornei o tamanho da lista comprimida.
'''

from itertools import groupby

class Solution:

    def compress(self, chars: list[str]) -> int:
        s = []

        if len(chars) == 1:
            # .extend() é usado quando tem 1 ou vários itens e quer extrair todos a outra lista
            s.extend(chars)
        
        else:
            # groupby agrupa os caracteres consecutivos
            # OBS: groupby do sql/pandas é diferente
            for letra, grupo in groupby(chars):
                # list converte grupo em uma lista comum
                # len conta quantos itens ficaram na lista
                qtd = len(list(grupo))
                s.append(letra)
                if qtd > 1:
                    s.extend(str(qtd))

        chars[:] = s

        return len(s)