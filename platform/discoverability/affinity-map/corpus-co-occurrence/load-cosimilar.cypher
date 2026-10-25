// channel3 /v1/similar family, run c3sim-2026-10-25
// input_hash ed357fa7bf86661c2c06f0d6ff4cf7f6e3a805f0e9617a3754703ae1ae0e588e
// apply after load.cypher
MATCH (a:Term {id: 'edwardian'}), (b:Term {id: 'metal_silver'}) MERGE (a)-[:CO_SIMILAR_WITH {count: 4, clean: 0, input_hash: 'ed357fa7bf86661c2c06f0d6ff4cf7f6e3a805f0e9617a3754703ae1ae0e588e'}]->(b);
MATCH (a:Term {id: 'georgian'}), (b:Term {id: 'ceremony_commitment'}) MERGE (a)-[:CO_SIMILAR_WITH {count: 8, clean: 1, input_hash: 'ed357fa7bf86661c2c06f0d6ff4cf7f6e3a805f0e9617a3754703ae1ae0e588e'}]->(b);
MATCH (a:Term {id: 'georgian'}), (b:Term {id: 'metal_silver'}) MERGE (a)-[:CO_SIMILAR_WITH {count: 2, clean: 0, input_hash: 'ed357fa7bf86661c2c06f0d6ff4cf7f6e3a805f0e9617a3754703ae1ae0e588e'}]->(b);
MATCH (a:Term {id: 'tarot_devil'}), (b:Term {id: 'gothic'}) MERGE (a)-[:CO_SIMILAR_WITH {count: 2, clean: 2, input_hash: 'ed357fa7bf86661c2c06f0d6ff4cf7f6e3a805f0e9617a3754703ae1ae0e588e'}]->(b);
MATCH (a:Term {id: 'tarot_star'}), (b:Term {id: 'celestial'}) MERGE (a)-[:CO_SIMILAR_WITH {count: 2, clean: 2, input_hash: 'ed357fa7bf86661c2c06f0d6ff4cf7f6e3a805f0e9617a3754703ae1ae0e588e'}]->(b);
