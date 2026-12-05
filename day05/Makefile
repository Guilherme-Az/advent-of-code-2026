JAVAC = javac
SRC   = $(wildcard *.java)
CLS   = $(SRC:.java=.class)

all: $(CLS)

%.class: $(SRC)
	$(JAVAC) $(SRC)

run: all
	@java Part1

clean:
	rm -f *.class

.PHONY: all run clean