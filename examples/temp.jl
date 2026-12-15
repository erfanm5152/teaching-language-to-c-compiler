
int main() {
  int i = 0;
  while(i<4){
    int j = 0;
    while(j<4){
        printInt(i*j);
        j++;
    }
    printString("--------");
    if (i % 2 == 0){
        printInt(i);
        printString("e");
    }else{
        printInt(i);
        printString("o");
    }
    printString("--------");
    i++;
  }
}