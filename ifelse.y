%{
#include<stdio.h>
#include<ctype.h>
int yylex();
void yyerror(char* s) {printf("Invalid\n");}
%}
%token IF ELSE ID
%%
S: STMT {printf("Valid\n");}

STMT: IF'('COND')'STMT ELSE STMT
    | IF'('COND')'STMT
    | ID ;

COND: ID'<'ID
    | ID'>'ID
%%

int yylex(){
	int c;
	while((c=getchar()) == ' ' || c == '\n');
	
	if (c == 'i') {getchar(); return IF;}
	if (c == 'e') {getchar(); return ELSE;}
	
	if(isalpha(c) || isdigit(c)) return ID;
	
	return c;
}

int main() {yyparse();}

