'''
Product of Array Except Self
https://leetcode.com/problems/product-of-array-except-self/?envType=study-plan-v2&envId=leetcode-75

Ideia: criar um array onde cada posição tem a multiplicação de todos os outros números
do array original, ignorando o número daquela própria posição.

Como cheguei: 1) fiz uma primeira versão tentando e não consegui;
2) pesquisei a aula do NeetCode e vi que ele utilizou prefix e postfix, então tentei entender a lógica 
com a explicação dele e consegui entender;
3) apliquei o código que ele fez na aula e mudei algumas coisas para ficar mais claro e mais legível;
4) utilizei a função enumerate para percorrer o array original e pegar o índice e o valor do número atual, 
e assim multiplicar o prefix e o postfix;
5) retornei o array com os valores multiplicados, ignorando o valor da posição atual.

Aula utilizada: https://www.youtube.com/watch?v=bNvIQI2wAjk

'''

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [1] * n

        prefix = 1
        for i, num in enumerate(nums):
            res[i] = prefix
            prefix *= num

        postfix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res