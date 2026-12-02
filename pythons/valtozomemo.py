import random

i = 1
print(f"i változó értéke: {i}, memória címe: {id(i)}")
i += 1
print(f"i változó értéke: {i}, memória címe: {id(i)}")
i += 1
print(f"i változó értéke: {i}, memória címe: {id(i)}")
j = i
print(f"j változó értéke: {j}, memória címe: {id(j)}")

