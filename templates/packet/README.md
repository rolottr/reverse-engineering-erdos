# Gate-0 Verifier Packet Template (Gate G4)

Copy this folder into `research/<N>/packet/` whenever a finite witness, counterexample, or bounded range is checked computationally. Every verifier must use exact integer/rational arithmetic (zero uncertified floats), avoid `-O`-strippable `assert`, and pass both self-test modes before sealing a receipt with `tools/packet_gate.py`.

## Usage

1. Replace `verify_witness()` in [`verify.py`](verify.py) with the exact predicate for your target claim and place any read-only witness data and manuscript summary (`README.md` or `proof.md`) in the same directory.
2. Run both self-test modes explicitly:
   ```sh
   python3 verify.py --self-test-control          # must exit 0 and print CONTROL_OK
   python3 verify.py --self-test-fault            # must exit 10 and print VIOLATION:
   ```
3. From the repository root, seal the real verification run with `tools/packet_gate.py` (which enforces timeout and memory caps, runs both self-tests explicitly when `--verify-self-tests` is passed, computes file and stdout SHA-256 digests, and refuses any `--self-test*` argument as a real receipt):
   ```sh
   python3 tools/packet_gate.py run \
     --script research/<N>/packet/verify.py --verify-self-tests \
     --out research/<N>/packet/gate0_receipt.json --timeout 10 --mem 2G
   python3 tools/packet_gate.py check \
     --packet-dir research/<N>/packet --require-doc --require-self-tests
   ```
4. Hand the frozen packet directory and `gate0_receipt.json` to an independent cross-family referee (`prompts/blind-referee.md`), who re-executes `verify.py` outside your directory and confirms an identical `stdout_sha256`.
