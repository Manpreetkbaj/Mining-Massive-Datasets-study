import java.util.*;
import java.util.concurrent.ThreadLocalRandom;

public class ReservoirSampling {

    public static <T> List<T> sample(
            Iterable<T> stream,
            int k) {

        List<T> reservoir = new ArrayList<>(k);
        int i = 0;

        for (T item : stream) {
            i++;

            if (i <= k) {
                reservoir.add(item);
            } else {
                int j = ThreadLocalRandom.current().nextInt(i);

                if (j < k) {
                    reservoir.set(j, item);
                }
            }
        }

        return reservoir;
    }
}
