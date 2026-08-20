import java.util.*;

public class PageRank {

    public static Map<String, Double> calculate(
            Map<String, List<String>> graph,
            double damping,
            int iterations) {

        int n = graph.size();
        Map<String, Double> rank = new HashMap<>();

        graph.keySet().forEach(
            node -> rank.put(node, 1.0 / n)
        );

        for (int iteration = 0; iteration < iterations; iteration++) {

            Map<String, Double> next = new HashMap<>();

            graph.keySet().forEach(
                node -> next.put(node, (1.0 - damping) / n)
            );

            for (var entry : graph.entrySet()) {

                String source = entry.getKey();
                List<String> targets = entry.getValue();

                if (targets.isEmpty()) continue;

                double contribution =
                    damping * rank.get(source) / targets.size();

                for (String target : targets) {
                    next.merge(target, contribution, Double::sum);
                }
            }

            rank = next;
        }

        return rank;
    }
}
