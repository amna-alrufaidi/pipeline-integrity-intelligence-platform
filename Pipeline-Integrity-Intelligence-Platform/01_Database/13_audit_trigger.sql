CREATE OR REPLACE TRIGGER PI_CORROSION_AUDIT_TRG
AFTER INSERT OR UPDATE OR DELETE
ON PI_CORROSION_READINGS
FOR EACH ROW
BEGIN
    IF INSERTING THEN
        INSERT INTO PI_AUDIT_LOG (
            TABLE_NAME, RECORD_ID, ACTION_TYPE,
            OLD_VALUE, NEW_VALUE, CHANGED_BY, CHANGE_DATE
        )
        VALUES (
            'PI_CORROSION_READINGS',
            :NEW.READING_ID,
            'INSERT',
            NULL,
            'Thickness=' || :NEW.WALL_THICKNESS_MM ||
            ', Corrosion Rate=' || :NEW.CORROSION_RATE,
            USER,
            SYSTIMESTAMP
        );

    ELSIF UPDATING THEN
        INSERT INTO PI_AUDIT_LOG (
            TABLE_NAME, RECORD_ID, ACTION_TYPE,
            OLD_VALUE, NEW_VALUE, CHANGED_BY, CHANGE_DATE
        )
        VALUES (
            'PI_CORROSION_READINGS',
            :NEW.READING_ID,
            'UPDATE',
            'Thickness=' || :OLD.WALL_THICKNESS_MM ||
            ', Corrosion Rate=' || :OLD.CORROSION_RATE,
            'Thickness=' || :NEW.WALL_THICKNESS_MM ||
            ', Corrosion Rate=' || :NEW.CORROSION_RATE,
            USER,
            SYSTIMESTAMP
        );

    ELSIF DELETING THEN
        INSERT INTO PI_AUDIT_LOG (
            TABLE_NAME, RECORD_ID, ACTION_TYPE,
            OLD_VALUE, NEW_VALUE, CHANGED_BY, CHANGE_DATE
        )
        VALUES (
            'PI_CORROSION_READINGS',
            :OLD.READING_ID,
            'DELETE',
            'Thickness=' || :OLD.WALL_THICKNESS_MM ||
            ', Corrosion Rate=' || :OLD.CORROSION_RATE,
            NULL,
            USER,
            SYSTIMESTAMP
        );
    END IF;
END;
/
