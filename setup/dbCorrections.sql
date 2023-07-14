-- remove hard-coded URLs from menu items
--use tsa_ct;
--update menuecomponent__2 set lnkextres='/webinterface/guest.php?language=eng' where objectID=3 and lang='en';
--update menuecomponent__2 set lnkextres='/webinterface/guest.php' where objectID=3 and lang='de';


-- Add missing headers in details table
use tsa_data;
--insert into feldnamen values('description', 'sample_rate', 'Abtastrate', 'Sample rate', NULL);
--insert into feldnamen values('description', 'bit_depth', 'Samplingtiefe', 'Bit depth', NULL);
--insert into feldnamen values('description', 'modification', '&Auml;nderungsdatum', 'Modification date', NULL);
--insert into feldnamen values('description', 'SourceFile', 'Quelldatei', 'Source file', NULL);
--insert into feldnamen values('description', 'StartTimeInSec', 'Startzeit in Sekunden', 'Start time in sec.', NULL);
--insert into feldnamen values('description', 'EndTimeInSec', 'Endzeit in Sekunden', 'End time in sec.', NULL);
--insert into feldnamen values('description', 'DurationInSec', 'Dauer in Sekunden', 'Duration in sec.', NULL);
--insert into feldnamen values('description', 'StartFrequency', 'Startfrequenz', 'Start frequency', NULL);
--insert into feldnamen values('description', 'EndFrequency', 'Endfrequenz', 'End frequency', NULL);
--insert into feldnamen values('description', 'DbId', 'Datenbank ID', 'Database ID', NULL);

-- Patch tsa data
alter table main drop column StartFrequency; -- not used
alter table main drop column EndFrequency; -- not used

-- Patch user permissions
use tsa_user_data;
alter table user_rights rename user_permissions;
alter table user_permissions add column id int NOT NULL; -- this is required by Django,, even if id is mostly 0
alter table user_permissions drop column public_material; -- not used
update user_permissions set view_details=1 where user_id=27; -- guest user can view details
alter table user_permissions drop column edit_tables; -- bad idea to allow this in the GUI
alter table users add column user_perm int;
update users set user_perm=(select id from user_permissions where user_permissions.user_id=users.user_id);
