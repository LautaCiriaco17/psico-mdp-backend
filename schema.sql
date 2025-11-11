CREATE TABLE IF NOT EXISTS professionals (
  id SERIAL PRIMARY KEY,
  slug TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  verified BOOLEAN DEFAULT FALSE,
  photo_url TEXT,
  short_bio TEXT,
  specialties TEXT,
  modalities TEXT,
  neighborhood TEXT,
  city TEXT DEFAULT 'Mar del Plata',
  fee_from INTEGER,
  whatsapp TEXT,
  email TEXT,
  plan TEXT DEFAULT 'free',
  plan_order INTEGER DEFAULT 0,
  active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
INSERT INTO professionals (slug,name,verified,photo_url,short_bio,specialties,modalities,neighborhood,fee_from,whatsapp,email,plan,plan_order)
VALUES
('juan-perez','Juan Pérez',TRUE,'https://placehold.co/800x500','Psicólogo TCC, adultos','ansiedad,depresion,tcc','online,presencial','Centro',15000,'5492235550000','juan@example.com','featured',10),
('maria-gomez','María Gómez',TRUE,'https://placehold.co/800x500','Adolescentes y parejas','adolescentes,pareja,psicoanalisis','presencial','La Perla',18000,'5492235551111','maria@example.com','basic',5)
ON CONFLICT DO NOTHING;
