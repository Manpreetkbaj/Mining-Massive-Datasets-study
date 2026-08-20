import java.util.BitSet;

public class BloomFilter {

    private final BitSet bits;
    private final int size;
    private final int hashFunctions;

    public BloomFilter(int size, int hashFunctions) {
        this.size = size;
        this.hashFunctions = hashFunctions;
        this.bits = new BitSet(size);
    }

    private int hash(String value, int seed) {
        return Math.floorMod(
            (value.hashCode() * 31) ^ seed,
            size
        );
    }

    public void add(String value) {
        for (int i = 0; i < hashFunctions; i++) {
            bits.set(hash(value, i));
        }
    }

    public boolean mightContain(String value) {
        for (int i = 0; i < hashFunctions; i++) {
            if (!bits.get(hash(value, i))) {
                return false;
            }
        }

        return true;
    }
}
