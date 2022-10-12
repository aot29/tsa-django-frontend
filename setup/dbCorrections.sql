/* remove hard-coded URLs from menu items */
use tsa_ct;
update menuecomponent__2 set lnkextres='/webinterface/guest.php?language=eng' where objectID=3 and lang='en';
update menuecomponent__2 set lnkextres='/webinterface/guest.php' where objectID=3 and lang='de';


/* Add missing headers in details table */
use tsa_data;
insert into feldnamen values('description', 'sample_rate', 'Abtastrate', 'Sample rate', NULL);
insert into feldnamen values('description', 'bit_depth', 'Samplingtiefe', 'Bit depth', NULL);
insert into feldnamen values('description', 'modification', '&Auml;nderungsdatum', 'Modification date', NULL);
insert into feldnamen values('description', 'SourceFile', 'Quelldatei', 'Source file', NULL);
insert into feldnamen values('description', 'StartTimeInSec', 'Startzeit in Sekunden', 'Start time in sec.', NULL);
insert into feldnamen values('description', 'EndTimeInSec', 'Endzeit in Sekunden', 'End time in sec.', NULL);
insert into feldnamen values('description', 'DurationInSec', 'Dauer in Sekunden', 'Duration in sec.', NULL);
insert into feldnamen values('description', 'StartFrequency', 'Startfrequenz', 'Start frequency', NULL);
insert into feldnamen values('description', 'EndFrequency', 'Endfrequenz', 'End frequency', NULL);
insert into feldnamen values('description', 'DbId', 'Datenbank ID', 'Database ID', NULL);
