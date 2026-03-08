table=[' ',' ',' ',' ',' ',' ',' ',' ',' ',' ']

def display(table):
	print('The Current Value is: ')
	print('-------------')
	print ('|'+' '+table[7]+' '+'|'+' '+ table[8]+' '+'|'+' '+table[9]+' '+'|')
	print('|'+'-----------'+'|')
	print ('|'+' '+table[4]+' '+'|'+' '+ table[5]+' '+'|'+' '+table[6]+' '+'|')  
	print('|'+'-----------'+'|')
	print ('|'+' '+table[1]+' '+'|'+' '+ table[2]+' '+'|'+' '+table[3]+' '+'|')
	print('-------------')
def userin():
 choice = ''
 while (choice not in ['1','2','3','4','5','6','7','8','9']) :
 	choice=input('Pick a Number Between (0-9): ')
 	if choice not in  ['1','2','3','4','5','6','7','8','9']:
 			print('Please Inter a Valid Value')
 return int(choice)

def turning(turn):
	if turn%2==1:
		return 'X'
	else:
		return 'O'	

def replacment(table,position):
	new = turning(turn)
	table[position] = new

	
	return table

def check_win(table,mark):
	return (

        (table[1] == mark and table[2] == mark and table[3] == mark) or
        (table[4] == mark and table[5] == mark and table[6] == mark) or
        (table[7] == mark and table[8] == mark and table[9] == mark) or
        (table[1] == mark and table[4] == mark and table[7] == mark) or
        (table[2] == mark and table[5] == mark and table[8] == mark) or
        (table[3] == mark and table[6] == mark and table[9] == mark) or
        (table[1] == mark and table[5] == mark and table[9] == mark) or
        (table[3] == mark and table[5] == mark and table[7] == mark)
    )

def logic():
	if check_win(table,'X') or check_win(table,'O'):
		return False
	else:
		return True	

turn=1	

game_on= True

while game_on==True:
	display(table)
	position=userin()
	table=replacment(table,position)
	if check_win(table,'O'):
		print('Congragulations! O Have Won the Game')
	elif check_win(table,'X'):
		print('Congragulations! X Have Won the Game')
	game_on=logic()
	display(table)	

	turn+=1