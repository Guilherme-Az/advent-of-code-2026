JAVAC = javac
SRC   = $(wildcard *.java)

all: .built

.built: $(SRC)
	$(JAVAC) $(SRC)
	@touch .built

run: all
	@echo "Part1: $$(java Part1)"
	@echo "Part2: $$(java Part2)"

run1: all
	@java Part1

run2: all
	@java Part2

clean:
	rm -f *.class .built

.PHONY: all run run1 run2 clean