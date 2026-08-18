# -*- coding: utf-8 -*-
"""
Faça um programa que receba dois números inteiros e gere os números inteiros que estão no
intervalo compreendido por eles.
"""

n1 = int(input('digite o primeiro numero: '))
n2 = int(input('digite o segundo numero:  '))


for inter in range(n1+1, n2):
    print(inter)


