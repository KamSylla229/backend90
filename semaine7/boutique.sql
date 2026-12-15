DROP TABLE IF EXISTS produits;
CREATE TABLE produits(
    id SERIAL PRIMARY KEY,
    nom TEXT NOT NULL,
    prix INTEGER NOT NULL
);

INSERT INTO produits (nom,prix)
VALUES ('cafe',2000);
INSERT INTO produits (nom,prix)
VALUES ('riz',5000);
INSERT INTO produits (nom,prix)
VALUES ('sucre',3000);
INSERT INTO produits (nom,prix)
VALUES ('lait',10000);

SELECT nom,prix FROM produits WHERE prix > 5000;

UPDATE produits SET prix= 4000 WHERE id=1 ;

DELETE FROM produits WHERE id=2;

SELECT id,nom,prix FROM produits ORDER BY id;

INSERT INTO produits (nom,prix)
VALUES (10000);


-- Exercice 2 : relation 1-N
DROP TABLE IF EXISTS commandes;   -- d'abord ce qui dépend
DROP TABLE IF EXISTS clients;

CREATE TABLE clients (
    id SERIAL PRIMARY KEY,
    nom TEXT NOT NULL,
    ville TEXT
);

CREATE TABLE commandes (
    id SERIAL PRIMARY KEY,
    client_id INTEGER NOT NULL REFERENCES clients(id),
    date_commande DATE NOT NULL,
    montant INTEGER NOT NULL
);

INSERT INTO clients (nom, ville) VALUES
  ('Awa', 'Cotonou'), ('Koffi', 'Parakou'), ('Fatou', 'Porto-Novo');

INSERT INTO commandes (client_id, date_commande, montant) VALUES
  (1, '2026-12-01', 15000), (1, '2026-12-10', 4000),
  (2, '2026-12-05', 8000),  (2, '2026-12-12', 2500),
  (1, '2026-12-14', 6000);   -- Fatou (id 3) : aucune commande

-- 3. Toutes les commandes avec le nom du client
SELECT clients.nom, commandes.date_commande, commandes.montant
FROM commandes
JOIN clients ON commandes.client_id = clients.id
ORDER BY commandes.date_commande;

-- 4. Seulement les commandes d'Awa
SELECT clients.nom, commandes.date_commande, commandes.montant
FROM commandes
JOIN clients ON commandes.client_id = clients.id
WHERE clients.nom = 'Awa';

-- 5. Client inexistant : refusé
INSERT INTO commandes (client_id, date_commande, montant)
VALUES (99, '2026-12-15', 1000);
-- ERROR: insert or update on table "commandes" violates foreign key constraint


-- Exercice 3 : compter et additionner par client
SELECT clients.nom,
       COUNT(commandes.id)           AS nb_commandes,
       COALESCE(SUM(commandes.montant), 0) AS total
FROM clients
LEFT JOIN commandes ON commandes.client_id = clients.id
GROUP BY clients.nom
ORDER BY total DESC;