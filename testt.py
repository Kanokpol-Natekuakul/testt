import random

score=0
lives=3
words=['pol','arm','pipo']

def update_clue(guess,secret_word,clue):
    for i in range(len(secret_word)):
        if guess== secret_word[i]:
            clue[i] = guess
    win=''.join(clue)==secret_word
    return win

while (len(words)>0) and (lives>0):
    random.shuffle(words)
    secret_word=words.pop()
    clue=list('?'*len(secret_word))



    while True:
        print(clue)
        print('ชีวิตที่เหลือ '+str(lives))
        guess=input('ทายมาสิ: ')

        if guess in secret_word:
            win=update_clue(guess,secret_word,clue)
            if win:
                print('ถูกต้อง '+secret_word)
                score=score+1
                print('Score: '+str(score))
                break
        else:
            print('ผิดจร้าาา')
            lives=lives-1
            if lives==0:
                print('แพ้แล้วว ' +secret_word)
                break

print('Final score: '+str(score))
print('Game end')
