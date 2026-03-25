%{
#include<stdio.h>
#include<ctype.h>
int yylex();
void yyerror(char* s){printf("Invalid\n");}
%}

%token NUM
%left '+' '-'
%left '*' '/'
%%
S:E {printf("Result: %d\n", $1);}
E:E'+'E {$$ = $1 + $3;}
 |E'-'E {$$ = $1 - $3;}
 |E'*'E {$$ = $1 * $3;}
 |E'/'E {$$ = $1 / $3;}
 |NUM {$$ = $1;}
 %%
 
 int yylex(){
 	int c;
 	while((c=getchar()) == ' ');
 	if(isdigit(c)){
 		yylval = c - '0';
 		return NUM;
 	}
 	return c;
 }
 
 int main(){
 	yyparse();
 }

