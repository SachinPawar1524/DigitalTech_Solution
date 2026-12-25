import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'digitaltech.settings')
django.setup()

from django.db import connection

cfg = connection.settings_dict
print('=' * 60)
print('Django is using  DATABASE:', cfg['NAME'], '| HOST:', cfg['HOST'], '| PORT:', cfg['PORT'], '| USER:', cfg['USER'])

def run(sql, params=None):
    with connection.cursor() as c:
        c.execute(sql, params or [])
        try:
            return c.fetchall()
        except Exception:
            return []

print('Server version  :', run('SELECT VERSION()')[0][0])
print('Current database:', run('SELECT DATABASE()')[0][0])

tables = connection.introspection.table_names()
print('Tables found    :', [t for t in tables if t.startswith('core_')])
print('Applied core migrations:', [r[0] for r in run("SELECT name FROM django_migrations WHERE app='core' ORDER BY id")])

def columns(table):
    return [r[0] for r in run(f'SHOW COLUMNS FROM {table}')]

def col_type(table, col):
    rows = run("SHOW COLUMNS FROM " + table + " LIKE %s", [col])
    return rows[0][1].lower() if rows else ''

print('-' * 60)

if 'core_student' not in tables:
    print('PROBLEM: table core_student does not exist. Run:  python manage.py migrate')
else:
    print('core_student columns BEFORE:', columns('core_student'))
    if 'user_id' in columns('core_student'):
        print('OK: user_id column already exists.')
    else:
        id_type = 'BIGINT' if 'big' in col_type('auth_user', 'id') else 'INT'
        print(f'Adding user_id ({id_type}) to core_student ...')
        try:
            run(f'ALTER TABLE core_student ADD COLUMN user_id {id_type} NULL')
            run('ALTER TABLE core_student ADD UNIQUE KEY core_student_user_id_uniq (user_id)')
            print('  column + unique key added.')
            try:
                run('ALTER TABLE core_student ADD CONSTRAINT core_student_user_fk '
                    'FOREIGN KEY (user_id) REFERENCES auth_user (id) ON DELETE SET NULL')
                print('  foreign key added.')
            except Exception as e:
                print('  (foreign key skipped, not needed for the site to work):', e)
        except Exception as e:
            print('  FAILED:', e)
    print('core_student columns AFTER :', columns('core_student'))

tables = connection.introspection.table_names()
if 'core_feepayment' in tables:
    print('OK: core_feepayment table already exists.')
elif 'core_student' in tables:
    print('Creating core_feepayment ...')
    base = ('CREATE TABLE core_feepayment ('
            'id BIGINT AUTO_INCREMENT PRIMARY KEY, '
            'amount DECIMAL(10,2) NOT NULL, '
            'paid_on DATE NOT NULL, '
            'method VARCHAR(10) NOT NULL, '
            'note VARCHAR(200) NOT NULL, '
            'student_id BIGINT NOT NULL{fk}) ENGINE=InnoDB')
    fk = ', CONSTRAINT core_feepayment_student_fk FOREIGN KEY (student_id) REFERENCES core_student (id) ON DELETE CASCADE'
    try:
        run(base.format(fk=fk))
        print('  created with foreign key.')
    except Exception as e1:
        try:
            run(base.format(fk=', KEY core_feepayment_student_idx (student_id)'))
            print('  created without foreign key:', e1)
        except Exception as e2:
            print('  FAILED:', e2)

print('=' * 60)
print('Done. Now refresh  http://127.0.0.1:8000/dashboard/')