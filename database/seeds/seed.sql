
-- Données fictives pour CYCLONE-PREVENTION

INSERT INTO users (name, email, password_hash)
VALUES
('Rado', 'rado@test.mg', 'DEMO_HASH_001'),
('Miora', 'miora@test.mg', 'DEMO_HASH_002');

INSERT INTO families (name, meeting_point, trusted_contact)
VALUES
('Famille Rado', 'École primaire du quartier', '0340000000');

INSERT INTO family_members (family_id, name, age, special_needs)
VALUES
(1, 'Rado', 25, NULL),
(1, 'Miora', 22, NULL),
(1, 'Soa', 8, 'Enfant');

INSERT INTO preparation_plans (family_id, checklist)
VALUES
(1, '[
  {"task": "Préparer une trousse de secours", "completed": false},
  {"task": "Stocker de l eau potable", "completed": false},
  {"task": "Identifier un lieu sûr", "completed": true}
]'::jsonb);

INSERT INTO safety_checks (user_id, family_id, expires_at)
VALUES
(1, 1, CURRENT_TIMESTAMP + INTERVAL '24 hours');

INSERT INTO damage_reports
(user_id, damage_type, description, latitude, longitude)
VALUES
(1, 'flood', 'Signalement fictif pour tester la plateforme',
 -18.9137, 47.5361);

INSERT INTO report_photos (report_id, photo_url)
VALUES
(1, 'https://example.com/demo-photo.jpg');
