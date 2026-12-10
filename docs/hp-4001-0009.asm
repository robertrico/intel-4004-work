; HP MCS-4 Exerciser COS-2, P4001-0009 mask ROM
; Inferred disassembly, 2026-12-09.
;
; Source: bytes seen on the running bus, two DSLogic captures (500 ms and
; 5 s, 456,582 cycles in the longer one) decoded with tools/dec4004.py.
; Every byte below was fetched by the 4004 and read the same every time.
; The image and the evidence are in docs/hp-4001-0009-rom.md.
;
; What is observed and what is inferred:
;   - Bytes, instruction boundaries and the jump targets marked "seen" are
;     observed in the trace.
;   - Labels, block names and every comment about purpose are inferred
;     from the code. HP's own source and intent are unknown.
;   - 0FD was never fetched. Its value is unknown.
;   - This 4001 ignores A3 (the high address nibble), so its 256 bytes
;     answer in all 16 pages. The program uses that on purpose: it calls
;     FFF, 71A and 320, and jumps to C18 and 824, which all land in this
;     page. Those targets are written as the program wrote them.
;
; JCN conditions: bit 8 = invert, 4 = accumulator zero, 2 = carry set,
; 1 = TEST pin at logic 0. Written below with these names:
;   Z  = 4 (A = 0)      NZ = C (A <> 0)
;   C  = 2 (carry = 1)  NC = A (carry = 0)
;   T0 = 1 (TEST = 0)   T1 = 9 (TEST = 1)
;
; RAM and port use:
;   Bank: the only DCL is in PORT (0F9). From 039 it runs five times with
;   R4 = 0 and carry set, selecting CM-RAM1, 2, 3, 0, 0, so all RAM
;   instructions run on CM-RAM0.
;   Chip: SRC X2 bits 3-2, matched against each 4002's P0 pin.
;   Chip 1 (P5 = 41/42, X2 = 4 seen): STEP port writes 1, 2, 4, cleared
;   to 0; status character 0 of register 0 is the pass toggle.
;   Chip 0 (P0, P2): all RAM data tests, the WALK port pattern, and the
;   end-of-pass port write of 8 or 2.

        ORG     000h

; ---------------------------------------------------------------------
; 000-001: reset vector, and the landing point after the FFF wrap.
; JMS FFF executes the NOP at FFF (= 0FF), the PC wraps to 000, WRR runs,
; and BBL 15 returns to the caller with 15 in the accumulator.
; ---------------------------------------------------------------------
RESET:  WRR                     ; 000 E2    write accumulator to the 4001 output port
        BBL     15              ; 001 CF    return, A = 15

; ---------------------------------------------------------------------
; 002: main program. Restarts here about every 57 ms (JUN 002 from
; 0D5 or 0DC, seen).
; ---------------------------------------------------------------------
MAIN:   FIM     P5,041h         ; 002 2A 41 select output port / register for step markers
        JMS     STEP            ; 004 50 DE step marker on the 4002 port
        JMS     SRCALL          ; 006 50 E5 put every register pair on the bus (SRC P0..P7)
        FIM     P0,0FEh         ; 008 20 FE point P0 at the FIN table
        JMS     FINALL          ; 00A 50 EE load all pairs from ROM: P1..P7 = FF, then P0 = FF
        JMS     SRCALL          ; 00C 50 E5 show them
        JMS     FINALL          ; 00E 50 EE P0 now = FF: load all pairs with 00
        JMS     SRCALL          ; 010 50 E5 show them

; Address-line and stack test: calls into pages F, 7 and 3, which mirror
; this page. Each returns through the FFF -> 000 wrap and BBL 15.
        FIM     P5,042h         ; 012 2A 42 next step-marker select
        JMS     0FFFh           ; 014 5F FF seen: NOP at FFF, wrap, WRR, BBL 15, back to 016
        JMS     071Ah           ; 016 57 1A seen: lands at 01A in page 7
        JUN     0824h           ; 018 48 24 executed as C18 (seen); continues at 024 as page 8
                                ;           (runs the RAM fill there; page 8 = this page)
PG7:    JMS     0FFFh           ; 01A 5F FF executed as 71A
        JMS     0320h           ; 01C 53 20 executed as 71C: lands at 020 in page 3
        JUN     0C18h           ; 01E 4C 18 executed as 71E: to 018 via page C
PG3:    JMS     0FFFh           ; 020 5F FF executed as 320
        JUN     0FFFh           ; 022 4F FF executed as 322: wrap, BBL 15 returns to 71E
                                ;           (the return address left by JMS 320 at 71C, seen)

; ---------------------------------------------------------------------
; 024: RAM fill with counting data, status characters and port check.
; Runs from page 8 (824-84E in the trace).
; ---------------------------------------------------------------------
FILL:   FIM     P1,0CBh         ; 024 22 CB R2 = C, R3 = B: loop counters
        CLB                     ; 026 F0    A = 0, carry = 0
        SRC     P5              ; 027 2B
        WMP                     ; 028 E1    4002 output port = 0
FILLCH: SRC     P0              ; 029 21    select RAM character (R0 R1)
        WRM                     ; 02A E0    write A
        IAC                     ; 02B F2    A + 1
        ISZ     R1,FILLCH       ; 02C 71 29 seen: 16 characters per register
        WR0                     ; 02E E4    then the four status characters,
        IAC                     ; 02F F2    counting on from the data
        WR1                     ; 030 E5
        IAC                     ; 031 F2
        WR2                     ; 032 E6
        IAC                     ; 033 F2
        WR3                     ; 034 E7
        INC     R0              ; 035 60    next RAM register
        ISZ     R2,FILLCH       ; 036 72 29 seen: 4 registers (R2 from C)
        STC                     ; 038 FA    carry = 1
PORTLP: JMS     PORT            ; 039 50 F7 seen: rotate R4, select bank, read 4001 port
        ISZ     R3,PORTLP       ; 03B 73 39 seen: 5 passes (R3 from B)
        SRC     P2              ; 03D 25
        STC                     ; 03E FA

; 03F-051: walking bit on the 4002 output port, with flag tests.
; RAL moves the carry through the accumulator; WMP puts it on the port.
; Loopback test of U7 O0 -> Q8 -> Q9 -> TEST (traced): writes 0001
; (TEST reads 1, 045 taken), 0010 (TEST reads 0, 04B taken), 0000 (exit
; at 049). Three steps per pass, matching the capture counts.
WALK:   RAL                     ; 03F F5
        WMP                     ; 040 E1    4002 output port = A
        JCN     NC,W1           ; 041 1A 47 jump if carry = 0 (seen)
W2:     JCN     NZ,W5           ; 043 1C 4F jump if A <> 0 (seen)
W3:     JCN     T1,WALK2        ; 045 19 50 jump if TEST = 1 (seen)
W1:     JCN     C,WALK2         ; 047 12 50 jump if carry = 1 (not taken in the captures)
        JCN     Z,SETUP         ; 049 14 52 jump if A = 0 (seen)
        JCN     T0,W2           ; 04B 11 43 jump if TEST = 0 (seen)
        JUN     W3              ; 04D 40 45 seen
W5:     CLB                     ; 04F F0
WALK2:  JUN     WALK            ; 050 40 3F seen

; ---------------------------------------------------------------------
; 052: set up the two RAM fill loops and enter the first through JIN.
; ---------------------------------------------------------------------
SETUP:  FIM     P6,066h         ; 052 2C 66 jump vector for JIN P6
        FIM     P7,059h         ; 054 2E 59 jump vector for JIN P7
        FIM     P0,000h         ; 056 20 00 RAM character 0
        JIN     P6              ; 058 3D    seen: to 066

; 059: fill A = A + R4 + R5, rotate, 16 x 16 passes (nested ISZ).
ADDFIL: SRC     P0              ; 059 21    (R0 R1 = 0: same character each time)
        ADD     R4              ; 05A 84
        ADD     R5              ; 05B 85
        WRM                     ; 05C E0    X2 here shows the value written (seen)
        RAR                     ; 05D F6
        ISZ     R4,ADDFIL       ; 05E 74 59 seen: inner, 16 passes
        ISZ     R5,ADDFIL       ; 060 75 59 seen: outer, 16 passes
        JMS     STEP            ; 062 50 DE
        JUN     ALU1            ; 064 40 75

; 066: fill A = A - R4 - R5, cleared each pass, 16 x 16 passes.
SUBENT: JMS     STEP            ; 066 50 DE
SUBFIL: SRC     P0              ; 068 21
        SUB     R4              ; 069 94
        SUB     R5              ; 06A 95
        WRM                     ; 06B E0
        CLB                     ; 06C F0
        ISZ     R4,SUBFIL       ; 06D 74 68 seen
        ISZ     R5,SUBFIL       ; 06F 75 68 seen
        CLB                     ; 071 F0
        SRC     P5              ; 072 2B
        WMP                     ; 073 E1    port = 0
        JIN     P7              ; 074 3F    seen: to 059

; ---------------------------------------------------------------------
; 075-0A0: accumulator instruction exerciser. Each loop runs one group of
; ALU instructions 16 times (ISZ R4) and writes the results to RAM.
; ---------------------------------------------------------------------
ALU1:   STC                     ; 075 FA
        INC     R8              ; 076 68
        LD      R8              ; 077 A8
        WRM                     ; 078 E0
        XCH     R9              ; 079 B9
        LD      R9              ; 07A A9
        WRR                     ; 07B E2    4001 output port
        DAA                     ; 07C FB
        WRM                     ; 07D E0
        ISZ     R4,ALU1         ; 07E 74 75 seen
        CLB                     ; 080 F0
ALU2:   DAC                     ; 081 F8
        WRM                     ; 082 E0
        KBP                     ; 083 FC
        WRM                     ; 084 E0
        ISZ     R4,ALU2         ; 085 74 81 seen
        CLB                     ; 087 F0
ALU3:   DAA                     ; 088 FB
        WRM                     ; 089 E0
        IAC                     ; 08A F2
        ISZ     R4,ALU3         ; 08B 74 88 seen
ALU4:   LDM     15              ; 08D DF
        WRM                     ; 08E E0
        TCC                     ; 08F F7
        WRM                     ; 090 E0
        JCN     NZ,ALU4         ; 091 1C 8D jump if A <> 0 (not taken in the captures)
        CLB                     ; 093 F0
        SRC     P5              ; 094 2B
        WMP                     ; 095 E1    port = 0
        LDM     15              ; 096 DF
        TCS                     ; 097 F9
        WRM                     ; 098 E0
        STC                     ; 099 FA
        TCS                     ; 09A F9
        WRM                     ; 09B E0
ALU5:   CMC                     ; 09C F3
        RAR                     ; 09D F6
        WRM                     ; 09E E0
        ISZ     R4,ALU5         ; 09F 74 9C seen

; ---------------------------------------------------------------------
; 0A1: read RAM back. RDM returns the data, RD0-RD3 the status characters
; (seen: RDM counting 1..F, RD0-RD3 0369 / 147A / 258B / 369C patterns).
; ---------------------------------------------------------------------
        FIM     P2,0C0h         ; 0A1 24 C0 R4 = C: 4 registers
READ:   SRC     P0              ; 0A3 21
        RDM                     ; 0A4 E9
        ISZ     R1,READ         ; 0A5 71 A3 seen: 16 characters
        RD0                     ; 0A7 EC
        RD1                     ; 0A8 ED
        RD2                     ; 0A9 EE
        RD3                     ; 0AA EF
        INC     R0              ; 0AB 60
        ISZ     R4,READ         ; 0AC 74 A3 seen

; 0AE: subtract-memory compare between two RAM registers.
        FIM     P0,020h         ; 0AE 20 20
        FIM     P1,030h         ; 0B0 22 30
CMPS:   SRC     P0              ; 0B2 21
        SBM                     ; 0B3 E8    A - RAM(P0)
        INC     R1              ; 0B4 61
        SRC     P1              ; 0B5 23
        SBM                     ; 0B6 E8    A - RAM(P1)
        WRM                     ; 0B7 E0
        ISZ     R3,CMPS         ; 0B8 73 B2 seen

; 0BA: add-memory pass over the same registers.
        FIM     P0,000h         ; 0BA 20 00 overwritten by the next FIM (as in the ROM)
        FIM     P0,010h         ; 0BC 20 10
        CLB                     ; 0BE F0
        SRC     P5              ; 0BF 2B
        WMP                     ; 0C0 E1    port = 0
CMPA:   SRC     P0              ; 0C1 21
        ADM                     ; 0C2 EB    A + RAM(P0)
        INC     R1              ; 0C3 61
        SRC     P1              ; 0C4 23
        ADM                     ; 0C5 EB    A + RAM(P1)
        WRM                     ; 0C6 E0
        ISZ     R3,CMPA         ; 0C7 73 C1 seen

; ---------------------------------------------------------------------
; 0C9: end of pass. Status character 0 of chip 1 alternates 0 / 1 each
; pass (seen), so the two exits alternate. Board wiring (traced):
; U7 = chip 0. O3 -> 4.7k -> Q10 (PNP) -> status lamp. O0 -> 10k -> Q8 ->
; Q9 -> TEST. Empty S.PASS/CON switch site on Q8's base via 8.3k: the
; pad by the S.PASS label is +5 V, the pad by CON is O3 (measured).
; Exit A writes 1000: lamp on until WALK rewrites the port 541 cycles
; (5.9 ms) later. With the middle pad open or on +5 V, O0 = 0 keeps
; TEST = 0 and 0D3 falls through (captured). With the middle pad on O3,
; O3 pulls Q8 on, Q9 off, TEST = 1, and 0D3 spins with the lamp lit:
; single pass. A bat-handle toggle connects its common to the terminal
; opposite the lever, so lever toward S.PASS = middle to O3. Inferred,
; not yet tested on the bench.
; ---------------------------------------------------------------------
        SRC     P5              ; 0C9 2B
        RD0                     ; 0CA EC    seen: 0, 1, 0, 1 ...
        JCN     Z,ODD           ; 0CB 14 D7 jump if A = 0 (seen, every other pass)
        LDM     8               ; 0CD D8
        SRC     P0              ; 0CE 21
        WMP                     ; 0CF E1    port = 8
        CLB                     ; 0D0 F0
        SRC     P5              ; 0D1 2B
        WR0                     ; 0D2 E4    flag = 0
HOLD:   JCN     T1,HOLD         ; 0D3 19 D3 spins while TEST = 1 (never taken with the site open)
        JUN     MAIN            ; 0D5 40 02 seen
ODD:    IAC                     ; 0D7 F2
        WR0                     ; 0D8 E4    flag = 1
        LDM     2               ; 0D9 D2
        SRC     P0              ; 0DA 21
        WMP                     ; 0DB E1    port = 2
        JUN     MAIN            ; 0DC 40 02 seen

; ---------------------------------------------------------------------
; Subroutines
; ---------------------------------------------------------------------
; STEP: write R11 to the 4002 output port selected by P5, then rotate R11
; left through a cleared carry: a moving step marker.
STEP:   SRC     P5              ; 0DE 2B
        LD      R11             ; 0DF AB
        CLC                     ; 0E0 F1
        WMP                     ; 0E1 E1
        RAL                     ; 0E2 F5
        XCH     R11             ; 0E3 BB
        BBL     0               ; 0E4 C0

; SRCALL: put each register pair on the bus in turn (SRC sends the pair in
; X2 and X3), so every register's contents can be watched.
SRCALL: SRC     P0              ; 0E5 21
        SRC     P1              ; 0E6 23
        SRC     P2              ; 0E7 25
        SRC     P3              ; 0E8 27
        SRC     P4              ; 0E9 29
        SRC     P5              ; 0EA 2B
        SRC     P6              ; 0EB 2D
        SRC     P7              ; 0EC 2F
        BBL     0               ; 0ED C0

; FINALL: load P1..P7, then P0, from the ROM byte P0 points at.
FINALL: FIN     P1              ; 0EE 32    seen: fetches FF from 0FE, or 00 from 0FF
        FIN     P2              ; 0EF 34
        FIN     P3              ; 0F0 36
        FIN     P4              ; 0F1 38
        FIN     P5              ; 0F2 3A
        FIN     P6              ; 0F3 3C
        FIN     P7              ; 0F4 3E
        FIN     P0              ; 0F5 30    P0 last: moves the pointer for the next call
        BBL     0               ; 0F6 C0

; PORT: rotate R4 left through carry, use it to select the RAM bank (DCL),
; read the 4001 input port (seen: always F).
PORT:   LD      R4              ; 0F7 A4
        RAL                     ; 0F8 F5
        DCL                     ; 0F9 FD
        XCH     R4              ; 0FA B4
        RDR                     ; 0FB EA
        BBL     0               ; 0FC C0

        ; 0FD: unknown byte, never fetched in either capture.
        ORG     0FEh
FINTAB: DB      0FFh            ; 0FE FF    FIN data: all ones
        DB      000h            ; 0FF 00    FIN data: all zeros; also the NOP executed at FFF
